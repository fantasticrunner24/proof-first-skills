# Criteria: provider-capability-probe

Corrections about what good looks like go in this file; corrections about how to work go in SKILL.md.

- [judged] Every capability the work depends on has a row, and none is inferred from docs or from a sibling endpoint.
- [judged] A capability the work does not depend on was not probed.
- [judged] A capability was skipped only if an earlier dated table already covers it and the provider has not changed.
- [judged] The fallback for a failing capability and the attempt and time cap were written down before probing.
- [judged] Attempts stayed within 2 per capability (one per shape for the request-shape probe) and about 10 minutes, with a once-only retry of a transient error or empty 200 not counted, and if exceeded the pre-declared fallback was taken and the facts logged.
- [judged] Each probe input resembled the workload (real image, real batch size, real audio), not a toy.
- [judged] When the source feeds an application, a real sample was passed through that application's own fetch, parse, normalize and eligibility path, and parsed and eligible counts are recorded apart from transport status.
- [judged] The provider's native path (its CLI or real `/v1/models` ids) was tried before any agentic client.
- [judged] For a local HTTP service, the raw body (with the file's `Content-Type`), multipart, and JSON-with-a-file-path shapes were each tried with one real sample, one attempt per shape, and which succeeded is recorded.
- [judged] Each row has status, latency, hidden token overhead, output shape, response bytes, and date.
- [judged] Each row's verdict is one of `works`, `works with adaptation (state it)`, `fails (fallback taken)`, or `unknown (gate or empty 200; fixture via browser)`.
- [judged] The table header records the provider, probe date, credential presence (never the value), caps in force, and the pre-declared fallback.
- [judged] Response bytes at the intended page or batch size were compared with every cap (per-response, per-run, timeouts, token limits), and the page size was chosen from that measurement.
- [judged] Reported input tokens were compared with what was sent to find hidden overhead.
- [judged] An empty 200 was checked against a browser view before being called absence, and a script-empty, browser-full endpoint is recorded as a client-fingerprint gate and known limitation.
- [judged] Empty results from the app were retried once and recorded as unknown, never as absence.
- [judged] No browser impersonation (spoofed headers, TLS or fingerprint mimicry) was used without the owner's explicit authorization.
- [judged] A silently ignored structured-output parameter is recorded as "prompt-stated schema, parse fenced JSON", not "supported".
- [judged] A new endpoint on a known provider has its own probe.
- [judged] A transient error was retried once before a failure was recorded, and the record says a retry was needed.
- [judged] No credential value appears in output, table, logs, or JSONL, with credentials checked for presence only.
- [judged] When a probe would spend money or hit a third party the user has not named, the user was told and asked first.
- [judged] The table is dated and pasted into the spec or plan under a "Provider capabilities" heading, and the build contracts cite it rather than the prose.
