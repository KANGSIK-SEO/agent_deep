# agent_deep

A very small demo built with two Claude Code sub-agents (Agents): one writes, the other verifies.

**This repository is not a Codyssey mission submission.** The mission itself (implementing and
experimenting with a NumPy autograd engine, AdamW, learning rate schedules, gradient clipping)
has already been submitted by running and verifying it directly in a separate repository
([homefake](https://github.com/KANGSIK-SEO/homefake)). This repository is a small portfolio demo
that takes those results and has "one agent explain them, another agent verify them, and then
rewrites them so even a grandmother could understand."

## Why it's this simple

I originally built this as a structure that called directly into Upstage Solar API + Strands
Agents SDK + Python. But since Claude Pro/Claude Code itself already has a sub-agent feature, I
was able to strip out all the external API keys, SDKs, and "OpenAI-compatible layer" stuff and do
the exact same thing with just two Agent calls in Claude Code. So I rebuilt it in this structure
with no external dependencies.

- **creative agent**: Writes a technical explanation using only the concepts and actual figures
  in `knowledge/mission_notes.md`.
- **critical agent**: Cross-checks the draft against the same figures (ground truth) to verify
  the numbers and claims are correct, and records PASS/FAIL along with any issues. (In this run,
  it PASSed — see `output/review_log.md`)
- **creative agent**: Rewrites the approved explanation into an easy 5-page version that even a
  grandmother could understand.

No API key, no package installation, no `.env` needed. It's just two calls inside Claude Code
with the roles split.

## Structure

```
knowledge/mission_notes.md   Core mission concepts + summary of actual experiment results (the single source of truth)
output/solution_explained.md Technical explanation that passed critical agent verification
output/review_log.md         critical agent's verification record (PASS/FAIL + issues)
output/grandma_version.md    5-page slide script for grandma
slides/build_slides.py       Pure Python script (no dependencies) that converts grandma_version.md into slide HTML
slides/index.html            The resulting output (just open it directly in a browser)
```

## Rebuilding the slides

```bash
python3 slides/build_slides.py
```
