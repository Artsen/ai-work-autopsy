# REV-0013 replacement-run protocol v2

## Trigger

The first live REV-0013 run (`20260906T172604Z-5bffa075`) stopped on execution order 1 because the informed response exhausted `max_output_tokens: 10000`.

The harness recorded:

- `trial_status: invalid`
- `response_status: incomplete`
- `incomplete_details.reason: max_output_tokens`
- one attempted informed call
- zero valid trials
- blind condition not run
- zero automatic retries/replacements

The invalid run and partial response remain preserved as execution provenance. They are not a valid reviewer result and must not be counted in verdict/convergence adjudication.

## Replacement authorization

A replacement run is authorized solely because the original trial failed the frozen response-envelope validity rule. The replacement is not motivated by the content, tone, objections, or implied verdict of the partial response.

The replacement run uses `config-v2.yaml`.

Everything remains identical to the first protocol except the output ceiling:

- model: `gpt-5.6-sol`
- reasoning effort: `high`
- service tier: `default`
- stateless calls
- no tools
- `store: false`
- one trial per condition
- same developer message
- same blind stimulus
- same informed appendix
- same random seed
- same no-retry rule for valid results
- same two conditions
- `max_output_tokens`: **10000 -> 24000**

The higher ceiling is an execution repair, not a substantive reviewer-instruction change.

## Adjudication rule

Only completed trials satisfying the harness validity rule may contribute reviewer verdicts or objection/convergence analysis.

The invalid first informed response may be cited only when discussing execution failure or reviewer-output-length diagnostics. It is not an additional evidence line, reviewer vote, or independent observation.

Blind and informed replacement calls remain provenance-distinct calls from the same model/configuration family and are not independent evidence merely because they are separate calls.