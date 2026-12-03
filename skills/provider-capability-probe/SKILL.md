---
name: provider-capability-probe
description: Probe an external or local service (LLM gateway, local HTTP service such as a transcription server, third-party or undocumented API) once per capability, with a representative real sample, before a spec is frozen or code is adapted to it, and record a dated capability table. Use this skill whenever a plan, spec, or build contract depends on what a provider accepts or returns, when the user names a gateway, model id, local server, or endpoint to build against, or when a live gate fails with a transport, size, or "not supported" error. Use it even if the user only says "wire it to X", "use this gateway / this API", or "does it support images/batches/audio", before any code is written.
---

# Provider capability probe

A spec that names a provider is a guess until the provider has been called. A test double proves the code matches the spec, not that the spec matches the world. This skill turns each guess into one measured row in a dated table that plans and build contracts cite.

## When it runs

Before freezing a spec, or before adapting code, to a service you have not yet called with the real workload. Skip a capability only if an earlier dated table already covers it and the provider has not changed.

## Procedure

1. **List the capabilities the work depends on.** One line each: image input, a 25-item batch, structured output, audio file, page size N, auth, streaming. If the work does not depend on it, do not probe it.
2. **Pre-declare the fallback and the cap.** Write down, before probing: what you do if a capability fails (other model, other service, drop the feature, leave it inert) and the budget: at most 2 attempts per capability (the request-shape probe in step 5 counts as one capability with one attempt per shape, three in all) and about 10 minutes in total. At the cap, take the fallback, log the facts, and move on. Repairing the provider is a separate task.
3. **Pick a representative sample from the real workload.** A real corpus thumbnail, a real 25-item request, a real audio file, the intended page size. A degenerate input (1px PNG, "hello", empty batch) tests the validator, not the capability. A failure on a toy input is not a finding; a pass on a toy input is not a pass.
4. **Use the provider's own native path first.** Its CLI or one-shot call, and its real model ids from its own `/v1/models` (or equivalent), not display names or guessed variants. Layer an agentic client (Codex, a framework, your build script) only after the native call works; otherwise you debug two things at once.
5. **For a local HTTP service, run the request-shape probe.** With one real sample, try each of, one attempt per shape: raw body (`Content-Type` of the file), multipart, JSON with a file path. Record which succeed. A shape copied from another spec that was never run inherits its assumptions.
6. **Measure, then record one row per capability** (see the table below). Capture the response byte size at the intended page or batch size and compare it with every configured cap: per-response, per-run, timeouts, token limits. Size pages from the measurement.
7. **Paste the table into the spec or plan** with the date. Build contracts cite the table, not the prose.
8. **Run the pre-flight checklist** (end of this file) before declaring the probe done.

## Rules that prevent the usual wrong conclusions

- **An empty 200 is not absence.** If a script gets empty results with HTTP 200 while a browser gets rows from the same endpoint, treat it as a client-fingerprint gate. Capture fixtures through the browser (the owner's pane or DevTools), record the gate as a known limitation, and offer an inert-but-honest feature. Impersonating a browser (spoofed headers, TLS or fingerprint mimicry) is bot-detection evasion: do not do it without the owner's explicit authorization. Treat empty-from-the-app as unknown: retry once, never record absence.
- **Hidden overhead counts.** Gateways may prepend tokens (one real gateway adds about 4,100). Compare reported input tokens with what you sent.
- **Ignored parameters are findings.** If a structured-output parameter is silently ignored, record "prompt-stated schema, parse fenced JSON", not "supported".
- **Sibling endpoints differ.** A new endpoint on a known provider needs its own probe; its items may be much heavier (a 50-item page exceeded a 2 MB cap that the old endpoint never approached).
- **Transport success is not consumer compatibility.** Before saying an external source works with an application, pass a real sample through that application's own fetch, parse, normalize and eligibility path, and record parsed and eligible counts apart from the HTTP status (a feed with 200 and visible entries yielded no candidates because link text carried whitespace). Keep the minimal failing shape as a regression fixture and fix it at the shared parsing boundary.
- **Never print credentials.** Check presence only (`[ -n "$VAR" ] && echo set`). Do not echo keys, auth headers, or cookies into logs, tables, or the spec. The helper script never records request headers.
- **No paid or external calls by default.** If a probe would spend money or hit a third party the user has not named, say so and ask first. Keep probes few: the cap above applies.
- **Retry transient errors once** (e.g. 402 from a fallback chain) before recording a failure, and record that a retry was needed. Any retry in these rules (a transient error, or an empty 200 above) happens once per capability or per shape and does not count against the attempt cap.

## Helper

`scripts/probe.py` (stdlib only) times one request and appends one JSON line (label, status, latency ms, response bytes, top-level JSON keys, error) to a JSONL file. It does not log headers or bodies.

```
python3 scripts/probe.py URL --label NAME --out probes.jsonl \
  [--method POST] [--data-file sample.wav --content-type audio/wav] \
  [--header "Authorization: Bearer $KEY"] [--timeout 30]
```

For multipart or other shapes, use curl or the provider's CLI and fill the row by hand. Header values given with `--header` are used for the request only and never written out.

## Output: the capability table

Use `references/capability-table.md` (template plus three worked examples drawn from past runs). One row per capability, dated, pasted into the spec or plan under a "Provider capabilities" heading.

Before declaring the probe done, also check the result against `criteria.md` in this folder.

## Pre-flight checklist (re-read before declaring the probe done)

- [ ] Every capability the work depends on has a row; none is inferred from docs or from a sibling endpoint.
- [ ] Each probe input resembled the workload (real image, real batch size, real audio), not a toy.
- [ ] Native path tried first (provider CLI / real `/v1/models` ids) before any agentic client.
- [ ] Local service: raw body, multipart, and JSON-path shapes each tried, results recorded.
- [ ] Each row has status, latency, hidden token overhead, output shape, response bytes, and date.
- [ ] Response bytes at the intended page/batch size compared with every cap (per-response, per-run, timeouts); page size chosen from that.
- [ ] Attempts stayed within 2 per capability (one per shape for the request-shape probe) and about 10 minutes; if exceeded, the pre-declared fallback was taken and the facts logged.
- [ ] Any empty 200 was checked against a browser view before being called absence; no browser impersonation used without explicit authorization.
- [ ] No credential value appears in output, table, logs, or JSONL (presence checks only).
- [ ] Table is dated and pasted into the spec/plan, and the contracts cite it.
