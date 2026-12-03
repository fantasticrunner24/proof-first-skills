# Capability table template

Paste under "Provider capabilities" in the spec or plan. One row per capability. Date every row; a row older than the provider's last change is a guess again.

Provider: `<name, base URL, version if known>`  Probed: `<YYYY-MM-DD>`  Credential: `<present / absent>` (never the value)
Caps in force: per-response `<N MB>`, per-run `<N>`, timeout `<N s>`, token limit `<N>`
Fallback if a row fails: `<pre-declared>`

| Capability | Probe input (real sample) | Status | Latency | Hidden overhead | Output shape | Response bytes @ intended size | vs caps | Verdict / adaptation | Date |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

Verdict values: `works`, `works with adaptation (state it)`, `fails (fallback taken)`, `unknown (gate or empty 200; fixture via browser)`.

## Worked example 1: LLM gateway (2026-09-03)

| Capability | Probe input | Status | Latency | Hidden overhead | Output shape | Bytes | vs caps | Verdict | Date |
|---|---|---|---|---|---|---|---|---|---|
| Text, small model | real 25-item batch | 200 | per run | ~4,100 input tokens prepended | Anthropic `/v1/messages` | n/a | ok | works | 2026-09-03 |
| Image input | real JPEG thumbnail from corpus (1px PNG rejected: toy input) | 200 | per run | same | text | n/a | ok | works with adaptation: real JPEG only; media type must match bytes (WebP behind .jpg rejected) | 2026-09-03 |
| Structured output (`output_config`) | real batch | 200 | per run | same | schema ignored; fenced JSON | n/a | ok | works with adaptation: state schema in prompt, parse fenced JSON | 2026-09-03 |
| Emoji in prompt | real post text | 500 "URI malformed" | n/a | n/a | error | n/a | n/a | adaptation: strip astral-plane characters | 2026-09-03 |

## Worked example 2: local HTTP service (local transcription API, 2026-09-07)

| Request shape | Probe input | Status | Verdict |
|---|---|---|---|
| Multipart POST | real audio file | CoreAudio unsupported-type error | fails |
| Raw `audio/wav` body | same file | 200 | works |
| JSON `{"path": "<abs file>"}` | same file | 200 | works (chosen; text only, no timestamps, so offsets stamped per 30 s chunk) |

## Worked example 3: payload size (new endpoint, 2026-09-30)

Shape probe passed (fields present). Size not recorded; the first live run at 50 items per page exceeded the 2 MB per-response cap. Correct row: `Response bytes @ 50 items: <measured> vs per-response cap 2 MB: exceeds -> page size reduced to N`.
