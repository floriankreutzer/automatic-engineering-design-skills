---
name: kreutzer-home-ios-design
description: Plan, implement or review the native Kreutzer-Nazarets Home iPhone interface in SwiftUI, including adaptive and foldable displays, native navigation, localization, accessibility, private account boundaries and device evidence. Use for actual native iOS work, not the Workplace web or PWA or Conference Manager.
---

# Kreutzer Home native iOS design

Read [the mandatory skill policy](references/skill-policy.md) and the [native scope and review matrix](references/required-design-review.md). Assess all 29 catalog skills once for this surface and apply the mandatory external SwiftUI expert skill as described in the matrix. Missing required sources are blocked; do not pretend a reference or name installs or loads a skill. No recursive profile loading.

## Product, architecture and ownership

Read the current target checkout's root and nested `AGENTS.md`, `CODING.md`, `SECURITY.md`, applicable design system, native app README, test plan and relevant sources. Resolve target ref and active task. Product contracts and security, semantic tokens, accessibility and existing decisions remain authoritative. Do not copy private source or document links into this public package. At the time this profile was created, the native app lives in the Workplace product candidate under `docs/toolchain/product-candidate/apps/mobile/`. Verify current path and SDK before work.

The native client is not a second backend or second AI runtime. Workplace owns business data, permissions and authorized commands; KNMCP owns model access, private sources and conversations. Use existing contracts; no direct database, AI provider, bypass or new dependency. Implement authorized work without displacing existing features. Profile changes do not authorize actual app edits, a device installation, credentials, or deployment.

## Native design

- Use SwiftUI system navigation, lists, forms, sheets and buttons before bespoke controls; use UIKit bridging only when needed. Apply Apple's [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) as native guidance, not a replacement brand. Use the existing approved Home/Pavurel semantic tokens and approved icon sources; prefer SF Symbols for appropriate native system actions. Do not copy React/Tailwind, CSS effects or Expo examples into SwiftUI.
- Read and apply the independently available `swiftui-expert:swiftui-expert-skill` by installed name to relevant SwiftUI topics; do not assume all host installations include it. Verify the actual source and current SDK. This profile does not redistribute that skill or grant an installation. Use `write-swift` for actual language and concurrency semantics, version-specific APIs and cancellation. Adopt neither custom Liquid Glass decoration nor a framework solely because a reference suggests it; system-native appearance follows the deployed OS. The project currently targets iOS 18 and Swift language mode 6; verify actual settings and gate newer APIs with `#available` and a compatible fallback.
- Match the user's functional journey and account-specific start choice without inventing features. Exercise normal and foldable iPhone sizes, orientation and Dynamic Type, safe area and keyboard; adapt using environment size classes, actual container geometry and system navigation. Reflow rather than crop. A size change must not repeat a command, disclosure or confirmation. No added iPad, macOS or second-display feature merely because SwiftUI supports it.
- Support DE/EN/RU user-facing labels and formatting as specified by project requirements; keep content and citations in their original language unless translation is explicitly requested. Test long labels, non-Latin text, amounts, dates and negation. Separate availability of OCR, dictation, speech and translation for the actual locale and signed device; no silent network fallback.
- Provide VoiceOver labels, grouping, reading order, actionable alternatives to gestures, keyboard/focus continuity, sufficient contrast, Dynamic Type and Reduce Motion/Transparency behavior. Never depend on motion, color, haptics, or a long-press alone. Native gestures and grouped transitions may use conceptual guidance from `gestures`/`choreograph` only, implementing with suitable SwiftUI primitives and interruption/cancel semantics.

## Privacy and evidence

Check neutral sign-in, loading, no access, empty, offline/unavailable and error/retry separately. Render no private content during background/screen capture/lock or stale access. Maintain separate approved personal/shared/project scopes, clear stale search/selection/caches and reject old replies or replayed confirmation after scope or permission change. An AI draft is distinct from a confirmed write; original sources and authorizations remain independently checkable. Server rights and command receipts are authoritative.

Perform the target's existing design-evidence and release checks, not a new unrelated suite. Source inspection, offline Swift/Node tests, Xcode compile, simulator, signed device, and account acceptance are distinct evidence. Use synthetic fixtures first, never real records or credentials for design examples. Test signed single-account before the second account under the owning acceptance plan. When SDK, simulator or device is unavailable, state the actual gap instead of claiming acceptance. No release or product activation from this profile.
