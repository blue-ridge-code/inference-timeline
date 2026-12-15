## Summary

<!-- What changed and why, in concise imperative prose. -->

Closes #<issue>

## Checklist

- [ ] Title follows the imperative standard (`<Imperative verb> <specific outcome>`)
- [ ] `python scripts/check_timeline.py` passes (CI also checks against the base branch)
- [ ] Every dated claim cites a source id that resolves in `sources`
- [ ] No node, edge or prediction ids deleted or renamed
- [ ] No frozen prediction fields edited (claim, criteria, made_on, author, check_by)
- [ ] New prediction? Owner approval recorded (AGENTS.md project gate)
- [ ] Metrics labelled with a `basis`; corrections appended to the node's `corrections`
- [ ] `docs/decisions.md` entry added if scope-affecting; CHANGELOG updated for schema changes
- [ ] No secrets, no unrelated changes
