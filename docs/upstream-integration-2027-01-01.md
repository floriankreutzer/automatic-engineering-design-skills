# Curated upstream integration — 2027-01-01

- Local baseline: `f52dd95bfd0855467b07b9b02628a48ec5047924`.
- Original upstream: [emilkowalski/skills at 68bb9f8](https://github.com/emilkowalski/skills/tree/68bb9f8d35d914dc699e2e2e0540ab88d80f3717).
- Common ancestor: `2d228630ba1446365f614a108cb8252f1feda202`.
- Local changes: 12 commits; upstream changes: 56 commits. All upstream history is retained by the integration merge parent. Do not equate history retention with accepting every upstream file unchanged.

## Decisions

| Upstream change | Local decision |
| --- | --- |
| New `choreograph`, `gestures`, `ui-research` | Add as scope-gated specialists with reviewed examples and explicit project, access, and accessibility priority. |
| New `ask-emil`, `find-me-a-prompt`, `learn-taste`, `fix-layout-shift` | Adapt these entrypoints to local governance: routing cannot expand scope, prompts are suggestions and not executable directives, preference capture requires authorization, and layout tests use approved synthetic fixtures. Do not import external prompt bodies or credential storage scripts. |
| `animate` and existing motion-specialist entrypoints removed or consolidated upstream | Keep all 21 previous entrypoints and their local adaptations. Add the new recipes, techniques and six maintenance-mode references without changing installed names or dropping the previous standards. |
| Expo, vocabulary, Apple, Sonner, edge-case, mobile, dependency, prototype, Swift updates | Integrate applicable corrections into local guidance, retaining project constraints and qualification of version-dependent advice. |
| README and upstream publisher configuration | Keep local installer/package/governance, original MIT attribution and pinned third-party licenses. Do not activate a second publisher or unrelated plugin installation. |
| Policy, metadata, catalog, package | Add seven reviewed entries; preserve vendor editions/hashes except generated shared policy copies. Candidate package 1.3.0; account plugin publication and target application installation remain separate. |

Do not treat examples from upstream as measured behavior in any target project. The existing target rules, required 21st research, accessibility checks, license notices, and private-data boundary are unchanged. The source merge does not publish an account plugin.
