---
name: workplace-app-design
description: Plan, implement or review Workplace (WORC) web and PWA interfaces, including neutral sign-in, Home and Pavurel workspaces, project boards and accessible responsive flows. Select this profile by product even when the active brand is Pavurel. Exclude Conference Manager, marketing pages and backend-only tasks.
---

# Workplace application design

Read [the mandatory skill policy](references/skill-policy.md) and the
[Workplace scope and review matrix](references/required-design-review.md).
Assess the whole catalog once. Apply every matching entry without separate
invocation. Reuse sources already read and avoid recursive routing.

## Identify the product and the task

Use this profile for Workplace web/PWA UI planning, implementation and review. Native Kreutzer-Nazarets Home SwiftUI work uses `kreutzer-home-ios-design`. First
resolve the target checkout, its current root and nested `AGENTS.md`, `CODING.md`,
`SECURITY.md`, design sources, tests and the affected components. For a candidate
under `docs/toolchain/product-candidate/`, read its README and lab instructions.
Check the actual target revision and distinguish a mockup, candidate, merged
implementation and running release. Report missing required sources as blocked.

Select the profile by product before considering the brand. The Pavurel
workspace uses Workplace interaction patterns. Keep Conference Manager roles,
icons, navigation, marketing copy and component contracts out of this flow.
Use authorized project references for original assets. Never send private
screens, names or data to a component search.

## Work through one user journey

1. State the actor, workspace, permitted action, starting view and expected
   result. For a review, inspect without edits. For implementation, reuse the
   shared component and semantic tokens, then extend the smallest relevant test.
2. Keep sign-in and preselection neutral. Derive the active context from
   authorized state. On a workspace switch, remove stale selections, cached
   private content and actions before showing the new context. Check denied
   access without disclosing another workspace's records.
3. Use Home as the design reference. Keep component structure, spacing,
   navigation, focus order and action semantics consistent across brands.
   Follow approved theme tokens for color, type and contrast. Keep provider
   marks intact and identify unavailable originals without inventing assets.
4. Verify the affected journey with the matrix. Separate observations from
   proposals and record scope, decisions, source evidence, actual test results
   and remaining blockers. Never claim a browser or device pass from a design
   document, a viewport width or an unexecuted test.
