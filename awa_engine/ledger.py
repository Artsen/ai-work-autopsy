"""SQLite semantic-ledger baseline for AUTO-0002.

The goal of this module is not to become a workflow engine. It exists to prove
that AWA's research semantics can live below any eventual orchestration runtime.

The ledger intentionally separates:

* semantic records from execution attempts;
* object status from freshness;
* dependency edges from prose/context views;
* operational retries from deliberate epistemic repeats;
* operational denial from epistemic adjudication;
* terminal exhaustion/failure from research completion.
"""

from __future__ import annotations

from collections import deque
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3
from typing import Any, Iterator, Mapping


TERMINAL_COMPLETION_STATES = frozenset({"complete", "complete_with_recorded_gaps"})
TERMINAL_NONCOMPLETION_STATES = frozenset(
    {
        "held_for_adjudication",
        "budget_exhausted",
        "iteration_exhausted",
        "search_saturated",
        "primary_source_unavailable",
        "validity_failure",
        "execution_error",
        "cancelled",
        "superseded",
    }
)

# These states must not be laundered into completion by merely issuing a second
# status transition with no terminal cause. A caller must explicitly resume the
# work into a nonterminal state first. held_for_adjudication is intentionally
# excluded because resolve_hold is the explicit adjudication path.
RESUME_REQUIRED_BEFORE_COMPLETION = frozenset(
    {
        "budget_exhausted",
        "iteration_exhausted",
        "validity_failure",
        "execution_error",
    }
)

EXECUTION_SUCCESS_STATES = frozenset({"success"})
EXECUTION_FAILURE_STATES = frozenset({"failed", "denied", "cancelled"})
EXECUTION_ATTEMPT_TYPES = frozenset(
    {
        "initial",
        "operational_retry",
        "epistemic_repeat",
        "historical_import",
    }
)

FRESHNESS_STATES = frozenset({"current", "stale"})


class LedgerError(ValueError):
    """Raised when an operation would violate a ledger invariant."""


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def _loads(value: str | None) -> Any:
    if value is None or value == "":
        return None
    return json.loads(value)


@dataclass(frozen=True)
class Record:
    id: str
    kind: str
    run_id: str
    status: str
    freshness: str
    terminal_cause: str | None
    payload: Mapping[str, Any]
    created_at: str
    updated_at: str


@dataclass(frozen=True)
class ExecutionAttempt:
    id: str
    run_id: str
    operation_id: str
    attempt_no: int
    attempt_type: str
    status: str
    outcome: str | None
    error: str | None
    input: Any
    output: Any
    metadata: Mapping[str, Any]
    created_at: str


class Ledger:
    """Small SQLite ledger with explicit research/provenance semantics."""

    def __init__(self, database: str | Path = ":memory:") -> None:
        self.database = str(database)
        self._connection = sqlite3.connect(self.database)
        self._connection.row_factory = sqlite3.Row
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._transaction_depth = 0
        self._initialize_schema()

    def close(self) -> None:
        self._connection.close()

    def __enter__(self) -> "Ledger":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:  # type: ignore[no-untyped-def]
        self.close()

    @contextmanager
    def transaction(self) -> Iterator[sqlite3.Connection]:
        """Group ledger mutations into one SQLite transaction.

        Ledger mutators normally commit autonomously. While this context is
        active they defer commits to the outermost transaction so compound
        semantic operations cannot persist a half-transition.
        """

        outermost = self._transaction_depth == 0
        if outermost:
            self._connection.execute("BEGIN")
        self._transaction_depth += 1
        try:
            yield self._connection
        except Exception:
            self._transaction_depth -= 1
            if outermost:
                self._connection.rollback()
            raise
        else:
            self._transaction_depth -= 1
            if outermost:
                self._connection.commit()

    def _commit_if_autonomous(self) -> None:
        if self._transaction_depth == 0:
            self._connection.commit()

    def _rollback_if_autonomous(self) -> None:
        if self._transaction_depth == 0:
            self._connection.rollback()

    def _initialize_schema(self) -> None:
        self._connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS records (
                id TEXT PRIMARY KEY,
                kind TEXT NOT NULL,
                run_id TEXT NOT NULL,
                status TEXT NOT NULL,
                freshness TEXT NOT NULL DEFAULT 'current',
                terminal_cause TEXT,
                payload_json TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

            CREATE INDEX IF NOT EXISTS idx_records_run_kind
                ON records(run_id, kind);

            CREATE TABLE IF NOT EXISTS dependency_edges (
                parent_id TEXT NOT NULL,
                child_id TEXT NOT NULL,
                relation TEXT NOT NULL,
                propagates_staleness INTEGER NOT NULL DEFAULT 1,
                metadata_json TEXT NOT NULL DEFAULT '{}',
                created_at TEXT NOT NULL,
                PRIMARY KEY(parent_id, child_id, relation),
                FOREIGN KEY(parent_id) REFERENCES records(id),
                FOREIGN KEY(child_id) REFERENCES records(id)
            );

            CREATE INDEX IF NOT EXISTS idx_dependencies_child
                ON dependency_edges(child_id);

            CREATE TABLE IF NOT EXISTS execution_attempts (
                id TEXT PRIMARY KEY,
                run_id TEXT NOT NULL,
                operation_id TEXT NOT NULL,
                attempt_no INTEGER NOT NULL,
                attempt_type TEXT NOT NULL,
                status TEXT NOT NULL,
                outcome TEXT,
                error TEXT,
                input_json TEXT,
                output_json TEXT,
                metadata_json TEXT NOT NULL DEFAULT '{}',
                created_at TEXT NOT NULL,
                UNIQUE(run_id, operation_id, attempt_no)
            );

            CREATE INDEX IF NOT EXISTS idx_attempts_operation
                ON execution_attempts(run_id, operation_id, attempt_no);

            CREATE TABLE IF NOT EXISTS state_transitions (
                sequence INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT NOT NULL,
                record_id TEXT NOT NULL,
                from_status TEXT,
                to_status TEXT NOT NULL,
                cause TEXT,
                metadata_json TEXT NOT NULL DEFAULT '{}',
                created_at TEXT NOT NULL,
                FOREIGN KEY(record_id) REFERENCES records(id)
            );
            """
        )
        self._connection.commit()

    # ------------------------------------------------------------------
    # Semantic records
    # ------------------------------------------------------------------

    def create_record(
        self,
        *,
        record_id: str,
        kind: str,
        run_id: str,
        status: str,
        payload: Mapping[str, Any] | None = None,
        freshness: str = "current",
        terminal_cause: str | None = None,
    ) -> Record:
        if not record_id or not kind or not run_id or not status:
            raise LedgerError("record_id, kind, run_id, and status are required")
        if freshness not in FRESHNESS_STATES:
            raise LedgerError(f"invalid freshness: {freshness}")
        self._validate_terminal_state(status, terminal_cause)
        now = _utc_now()
        try:
            self._connection.execute(
                """
                INSERT INTO records(
                    id, kind, run_id, status, freshness, terminal_cause,
                    payload_json, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    record_id,
                    kind,
                    run_id,
                    status,
                    freshness,
                    terminal_cause,
                    _json(dict(payload or {})),
                    now,
                    now,
                ),
            )
            self._connection.execute(
                """
                INSERT INTO state_transitions(
                    run_id, record_id, from_status, to_status, cause, metadata_json, created_at
                ) VALUES (?, ?, NULL, ?, 'created', '{}', ?)
                """,
                (run_id, record_id, status, now),
            )
        except sqlite3.IntegrityError as exc:
            self._rollback_if_autonomous()
            raise LedgerError(
                f"record already exists or violates integrity: {record_id}"
            ) from exc
        self._commit_if_autonomous()
        return self.get_record(record_id)

    def get_record(self, record_id: str) -> Record:
        row = self._connection.execute(
            "SELECT * FROM records WHERE id = ?", (record_id,)
        ).fetchone()
        if row is None:
            raise LedgerError(f"unknown record: {record_id}")
        return self._record_from_row(row)

    def maybe_get_record(self, record_id: str) -> Record | None:
        row = self._connection.execute(
            "SELECT * FROM records WHERE id = ?", (record_id,)
        ).fetchone()
        return None if row is None else self._record_from_row(row)

    def list_records(
        self, *, run_id: str | None = None, kind: str | None = None
    ) -> list[Record]:
        where: list[str] = []
        params: list[Any] = []
        if run_id is not None:
            where.append("run_id = ?")
            params.append(run_id)
        if kind is not None:
            where.append("kind = ?")
            params.append(kind)
        sql = "SELECT * FROM records"
        if where:
            sql += " WHERE " + " AND ".join(where)
        sql += " ORDER BY id"
        return [self._record_from_row(row) for row in self._connection.execute(sql, params)]

    def update_payload(
        self, record_id: str, payload: Mapping[str, Any], *, merge: bool = True
    ) -> Record:
        current = self.get_record(record_id)
        next_payload = dict(current.payload) if merge else {}
        next_payload.update(payload)
        now = _utc_now()
        self._connection.execute(
            "UPDATE records SET payload_json = ?, updated_at = ? WHERE id = ?",
            (_json(next_payload), now, record_id),
        )
        self._commit_if_autonomous()
        return self.get_record(record_id)

    def set_status(
        self,
        record_id: str,
        status: str,
        *,
        terminal_cause: str | None = None,
        cause: str | None = None,
        metadata: Mapping[str, Any] | None = None,
    ) -> Record:
        current = self.get_record(record_id)
        self._validate_terminal_state(status, terminal_cause)
        if (
            current.status in RESUME_REQUIRED_BEFORE_COMPLETION
            and status in TERMINAL_COMPLETION_STATES
        ):
            raise LedgerError(
                f"{current.status} cannot transition directly to {status}; "
                "resume into a nonterminal state first"
            )
        now = _utc_now()
        self._connection.execute(
            """
            UPDATE records
            SET status = ?, terminal_cause = ?, updated_at = ?
            WHERE id = ?
            """,
            (status, terminal_cause, now, record_id),
        )
        self._connection.execute(
            """
            INSERT INTO state_transitions(
                run_id, record_id, from_status, to_status, cause, metadata_json, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                current.run_id,
                record_id,
                current.status,
                status,
                cause,
                _json(dict(metadata or {})),
                now,
            ),
        )
        self._commit_if_autonomous()
        return self.get_record(record_id)

    def set_freshness(self, record_id: str, freshness: str) -> Record:
        if freshness not in FRESHNESS_STATES:
            raise LedgerError(f"invalid freshness: {freshness}")
        now = _utc_now()
        result = self._connection.execute(
            "UPDATE records SET freshness = ?, updated_at = ? WHERE id = ?",
            (freshness, now, record_id),
        )
        if result.rowcount != 1:
            raise LedgerError(f"unknown record: {record_id}")
        self._commit_if_autonomous()
        return self.get_record(record_id)

    def is_complete(self, record_id: str) -> bool:
        return self.get_record(record_id).status in TERMINAL_COMPLETION_STATES

    @staticmethod
    def _validate_terminal_state(status: str, terminal_cause: str | None) -> None:
        if status in TERMINAL_COMPLETION_STATES and terminal_cause in {
            "budget_exhausted",
            "iteration_exhausted",
            "validity_failure",
            "execution_error",
        }:
            raise LedgerError(
                f"{terminal_cause} cannot satisfy completion state {status}"
            )
        if status in {"budget_exhausted", "iteration_exhausted"} and terminal_cause not in {
            None,
            status,
        }:
            raise LedgerError(
                f"terminal cause {terminal_cause!r} conflicts with status {status!r}"
            )

    @staticmethod
    def _record_from_row(row: sqlite3.Row) -> Record:
        return Record(
            id=row["id"],
            kind=row["kind"],
            run_id=row["run_id"],
            status=row["status"],
            freshness=row["freshness"],
            terminal_cause=row["terminal_cause"],
            payload=_loads(row["payload_json"]) or {},
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

    # ------------------------------------------------------------------
    # Dependencies / invalidation
    # ------------------------------------------------------------------

    def link_dependency(
        self,
        parent_id: str,
        child_id: str,
        relation: str,
        *,
        propagates_staleness: bool = True,
        metadata: Mapping[str, Any] | None = None,
    ) -> None:
        if parent_id == child_id:
            raise LedgerError("self dependencies are not allowed")
        self.get_record(parent_id)
        self.get_record(child_id)
        try:
            self._connection.execute(
                """
                INSERT INTO dependency_edges(
                    parent_id, child_id, relation, propagates_staleness,
                    metadata_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    parent_id,
                    child_id,
                    relation,
                    int(propagates_staleness),
                    _json(dict(metadata or {})),
                    _utc_now(),
                ),
            )
        except sqlite3.IntegrityError as exc:
            self._rollback_if_autonomous()
            raise LedgerError(
                f"duplicate/invalid dependency: {parent_id} -> {child_id} ({relation})"
            ) from exc
        self._commit_if_autonomous()

    def direct_dependents(
        self, record_id: str, *, propagating_only: bool = False
    ) -> list[str]:
        self.get_record(record_id)
        sql = "SELECT child_id FROM dependency_edges WHERE parent_id = ?"
        params: list[Any] = [record_id]
        if propagating_only:
            sql += " AND propagates_staleness = 1"
        sql += " ORDER BY child_id"
        return [row[0] for row in self._connection.execute(sql, params)]

    def direct_dependencies(self, record_id: str) -> list[str]:
        self.get_record(record_id)
        rows = self._connection.execute(
            "SELECT parent_id FROM dependency_edges WHERE child_id = ? ORDER BY parent_id",
            (record_id,),
        )
        return [row[0] for row in rows]

    def descendants(
        self, record_id: str, *, propagating_only: bool = True
    ) -> list[str]:
        self.get_record(record_id)
        seen: set[str] = set()
        queue: deque[str] = deque([record_id])
        while queue:
            parent = queue.popleft()
            for child in self.direct_dependents(
                parent, propagating_only=propagating_only
            ):
                if child not in seen:
                    seen.add(child)
                    queue.append(child)
        return sorted(seen)

    def ancestors(
        self, record_id: str, *, propagating_only: bool = False
    ) -> list[str]:
        """Return every upstream dependency reachable from a record."""

        self.get_record(record_id)
        seen: set[str] = set()
        queue: deque[str] = deque([record_id])
        while queue:
            child = queue.popleft()
            sql = "SELECT parent_id FROM dependency_edges WHERE child_id = ?"
            params: list[Any] = [child]
            if propagating_only:
                sql += " AND propagates_staleness = 1"
            sql += " ORDER BY parent_id"
            for row in self._connection.execute(sql, params):
                parent = row[0]
                if parent not in seen:
                    seen.add(parent)
                    queue.append(parent)
        return sorted(seen)

    def mark_dependents_stale(
        self,
        record_id: str,
        *,
        cause: str,
        include_origin: bool = False,
    ) -> list[str]:
        targets = self.descendants(record_id, propagating_only=True)
        if include_origin:
            targets = sorted(set(targets) | {record_id})
        now = _utc_now()
        for target in targets:
            current = self.get_record(target)
            if current.freshness == "stale":
                continue
            payload = dict(current.payload)
            reasons = list(payload.get("stale_reasons", []))
            reasons.append({"origin": record_id, "cause": cause})
            payload["stale_reasons"] = reasons
            self._connection.execute(
                """
                UPDATE records
                SET freshness = 'stale', payload_json = ?, updated_at = ?
                WHERE id = ?
                """,
                (_json(payload), now, target),
            )
        self._commit_if_autonomous()
        return targets

    def supersede(
        self,
        record_id: str,
        *,
        replacement_id: str | None = None,
        cause: str = "material upstream record superseded",
    ) -> list[str]:
        if replacement_id is not None:
            self.get_record(replacement_id)
        with self.transaction():
            current = self.get_record(record_id)
            payload = dict(current.payload)
            if replacement_id is not None:
                payload["superseded_by"] = replacement_id
                self.update_payload(record_id, payload, merge=False)
            self.set_status(
                record_id,
                "superseded",
                terminal_cause="superseded",
                cause=cause,
                metadata={"replacement_id": replacement_id},
            )
            targets = self.mark_dependents_stale(record_id, cause=cause)
        return targets

    def explain_path(self, origin_id: str, target_id: str) -> list[dict[str, Any]]:
        """Return one shortest dependency path from origin to target."""

        self.get_record(origin_id)
        self.get_record(target_id)
        if origin_id == target_id:
            return []
        queue: deque[str] = deque([origin_id])
        previous: dict[str, tuple[str, str]] = {}
        visited = {origin_id}
        found = False
        while queue and not found:
            parent = queue.popleft()
            rows = self._connection.execute(
                """
                SELECT child_id, relation
                FROM dependency_edges
                WHERE parent_id = ?
                ORDER BY child_id, relation
                """,
                (parent,),
            )
            for row in rows:
                child = row["child_id"]
                if child in visited:
                    continue
                visited.add(child)
                previous[child] = (parent, row["relation"])
                if child == target_id:
                    found = True
                    break
                queue.append(child)
        if not found:
            return []
        steps: list[dict[str, Any]] = []
        node = target_id
        while node != origin_id:
            parent, relation = previous[node]
            steps.append({"parent": parent, "relation": relation, "child": node})
            node = parent
        steps.reverse()
        return steps

    # ------------------------------------------------------------------
    # Execution attempts
    # ------------------------------------------------------------------

    def record_attempt(
        self,
        *,
        attempt_id: str,
        run_id: str,
        operation_id: str,
        attempt_type: str,
        status: str,
        outcome: str | None = None,
        error: str | None = None,
        input_value: Any = None,
        output_value: Any = None,
        metadata: Mapping[str, Any] | None = None,
        attempt_no: int | None = None,
    ) -> ExecutionAttempt:
        if attempt_type not in EXECUTION_ATTEMPT_TYPES:
            raise LedgerError(f"invalid attempt type: {attempt_type}")
        if status not in EXECUTION_SUCCESS_STATES | EXECUTION_FAILURE_STATES:
            raise LedgerError(f"invalid execution status: {status}")
        if status in EXECUTION_FAILURE_STATES and output_value is not None:
            raise LedgerError("failed/denied/cancelled attempts cannot carry successful output")
        if status == "success" and error:
            raise LedgerError("successful attempts cannot carry an error")
        if attempt_no is None:
            row = self._connection.execute(
                """
                SELECT COALESCE(MAX(attempt_no), 0) + 1
                FROM execution_attempts
                WHERE run_id = ? AND operation_id = ?
                """,
                (run_id, operation_id),
            ).fetchone()
            attempt_no = int(row[0])
        if attempt_no < 1:
            raise LedgerError("attempt_no must be >= 1")
        try:
            self._connection.execute(
                """
                INSERT INTO execution_attempts(
                    id, run_id, operation_id, attempt_no, attempt_type,
                    status, outcome, error, input_json, output_json,
                    metadata_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    attempt_id,
                    run_id,
                    operation_id,
                    attempt_no,
                    attempt_type,
                    status,
                    outcome,
                    error,
                    None if input_value is None else _json(input_value),
                    None if output_value is None else _json(output_value),
                    _json(dict(metadata or {})),
                    _utc_now(),
                ),
            )
        except sqlite3.IntegrityError as exc:
            self._rollback_if_autonomous()
            raise LedgerError(
                f"duplicate execution attempt: {run_id}/{operation_id}/{attempt_no}"
            ) from exc
        self._commit_if_autonomous()
        return self.get_attempt(attempt_id)

    def get_attempt(self, attempt_id: str) -> ExecutionAttempt:
        row = self._connection.execute(
            "SELECT * FROM execution_attempts WHERE id = ?", (attempt_id,)
        ).fetchone()
        if row is None:
            raise LedgerError(f"unknown attempt: {attempt_id}")
        return self._attempt_from_row(row)

    def attempts_for(self, run_id: str, operation_id: str) -> list[ExecutionAttempt]:
        rows = self._connection.execute(
            """
            SELECT * FROM execution_attempts
            WHERE run_id = ? AND operation_id = ?
            ORDER BY attempt_no
            """,
            (run_id, operation_id),
        )
        return [self._attempt_from_row(row) for row in rows]

    @staticmethod
    def _attempt_from_row(row: sqlite3.Row) -> ExecutionAttempt:
        return ExecutionAttempt(
            id=row["id"],
            run_id=row["run_id"],
            operation_id=row["operation_id"],
            attempt_no=row["attempt_no"],
            attempt_type=row["attempt_type"],
            status=row["status"],
            outcome=row["outcome"],
            error=row["error"],
            input=_loads(row["input_json"]),
            output=_loads(row["output_json"]),
            metadata=_loads(row["metadata_json"]) or {},
            created_at=row["created_at"],
        )

    # ------------------------------------------------------------------
    # Human adjudication projection
    # ------------------------------------------------------------------

    _HOLD_REQUIRED_FIELDS = frozenset(
        {
            "reason",
            "question_or_objective",
            "decision_target",
            "support",
            "counterevidence",
            "source_locators",
            "uncertainty",
            "prechecks",
            "downstream_impact",
        }
    )

    def validate_hold(self, record_id: str) -> Record:
        record = self.get_record(record_id)
        if record.status != "held_for_adjudication":
            raise LedgerError(f"record is not held for adjudication: {record_id}")
        missing = self._HOLD_REQUIRED_FIELDS - set(record.payload)
        if missing:
            raise LedgerError(
                f"human hold {record_id} missing context fields: {sorted(missing)}"
            )
        return record

    def render_hold_markdown(self, record_id: str) -> str:
        record = self.validate_hold(record_id)
        payload = record.payload

        def render_items(value: Any) -> str:
            if isinstance(value, list):
                return "\n".join(f"- {item}" for item in value) or "- none"
            if isinstance(value, dict):
                return "\n".join(f"- **{k}:** {v}" for k, v in value.items()) or "- none"
            return str(value)

        sections = [
            f"# Human adjudication — {record.id}",
            "",
            "## Why you are being interrupted",
            render_items(payload["reason"]),
            "",
            "## Research question / objective",
            render_items(payload["question_or_objective"]),
            "",
            "## Decision target",
            render_items(payload["decision_target"]),
            "",
            "## Strongest support",
            render_items(payload["support"]),
            "",
            "## Strongest counterevidence",
            render_items(payload["counterevidence"]),
            "",
            "## Source locators",
            render_items(payload["source_locators"]),
            "",
            "## Residual uncertainty",
            render_items(payload["uncertainty"]),
            "",
            "## Automated pre-checks already run",
            render_items(payload["prechecks"]),
            "",
            "## Downstream impact",
            render_items(payload["downstream_impact"]),
            "",
            "A decision here is a durable adjudication event. The packet is a view over the ledger, not the ledger itself.",
            "",
        ]
        return "\n".join(sections)

    def resolve_hold(
        self,
        record_id: str,
        *,
        decision: str,
        rationale: str,
        next_status: str = "complete",
    ) -> Record:
        self.validate_hold(record_id)
        if decision not in {"accept", "revise", "reject", "defer"}:
            raise LedgerError(f"invalid adjudication decision: {decision}")
        with self.transaction():
            self.update_payload(
                record_id,
                {
                    "adjudication": {
                        "decision": decision,
                        "rationale": rationale,
                        "decided_at": _utc_now(),
                    }
                },
            )
            resolved = self.set_status(
                record_id,
                next_status,
                cause="human adjudication resolved",
                metadata={"decision": decision},
            )
        return resolved

    # ------------------------------------------------------------------
    # Inspection helpers
    # ------------------------------------------------------------------

    def transitions_for(self, record_id: str) -> list[dict[str, Any]]:
        self.get_record(record_id)
        rows = self._connection.execute(
            """
            SELECT sequence, run_id, record_id, from_status, to_status,
                   cause, metadata_json, created_at
            FROM state_transitions
            WHERE record_id = ?
            ORDER BY sequence
            """,
            (record_id,),
        )
        return [
            {
                "sequence": row["sequence"],
                "run_id": row["run_id"],
                "record_id": row["record_id"],
                "from_status": row["from_status"],
                "to_status": row["to_status"],
                "cause": row["cause"],
                "metadata": _loads(row["metadata_json"]) or {},
                "created_at": row["created_at"],
            }
            for row in rows
        ]

    def counts_by_kind(self, run_id: str) -> dict[str, int]:
        rows = self._connection.execute(
            """
            SELECT kind, COUNT(*) AS n
            FROM records
            WHERE run_id = ?
            GROUP BY kind
            ORDER BY kind
            """,
            (run_id,),
        )
        return {row["kind"]: int(row["n"]) for row in rows}

    def edge_count(self) -> int:
        row = self._connection.execute("SELECT COUNT(*) FROM dependency_edges").fetchone()
        return int(row[0])
