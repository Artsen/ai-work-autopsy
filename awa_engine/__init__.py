"""Prototype semantic ledger for AUTO-0002.

This package is intentionally small.  It exists to test the semantic/provenance
requirements frozen by AUTO-0001 before the project selects an orchestration
runtime.
"""

from .ledger import Ledger, LedgerError, TERMINAL_COMPLETION_STATES

__all__ = ["Ledger", "LedgerError", "TERMINAL_COMPLETION_STATES"]
