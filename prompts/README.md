# Prompt versions

`PROMPT.md` in the repo root is the canonical prompt. The only copy you edit by hand is that file. The prompt block in `README.md` is generated.

Versioning rule:

1. Every published wording lives in this folder as `<version>.md`, byte for byte (for example `kubernetes-v1.md`).
2. Never edit a published snapshot. Old results name its SHA-256, so it must stay intact.
3. To change the wording, copy the new text to `prompts/kubernetes-v2.md`, update `PROMPT.md` to match, and run `python3 scripts/bench.py build`.
4. Results of the old version stay valid for that version only. Do not compare across versions.

`python3 scripts/bench.py check` fails if `PROMPT.md` matches no snapshot, or if a run names a hash with no snapshot.
