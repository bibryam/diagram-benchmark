# Prompt versions

`PROMPT.md` in the repo root is the canonical prompt. The only copy you edit by hand is that file. The prompt copy in `README.md` is generated.

Versioning rule:

1. Every published wording lives in this folder as `<version>.md`, byte for byte (for example `kubernetes-v1.md`).
2. Never edit a published snapshot. Old results name its SHA-256, so it must stay intact.
3. To change the wording, copy the new text to `prompts/kubernetes-v2.md`, update `PROMPT.md` to match, and run `python3 scripts/bench.py build`.
4. Results of the old version stay valid for that version only. Do not compare across versions.
5. To run an older or newer version without changing `PROMPT.md`, pass `--prompt <version>` to `run`, `process` or `import`; the run then reads `prompts/<version>.md`. Each run records `prompt.version` and `prompt.sha256`, and the skip rule keys on them, so a new version never skips because an old version already succeeded.

`python3 scripts/bench.py check` fails if `PROMPT.md` matches no snapshot, or if a run names a hash with no snapshot.
