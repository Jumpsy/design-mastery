# Design for Apple platforms

Use these rules when the target is a native iOS or iPadOS app, or when its actual
target is macOS, watchOS, tvOS, or visionOS. Confirm the target platform, framework,
minimum OS, and supported input modes before choosing components. For a website
viewed on an iPhone, use web semantics and responsive layout, with touch and safe-area
checks. For an explicitly styled prototype, label simulated system behavior.

## Platform decisions

| If the task calls for… | Use | Avoid |
| --- | --- | --- |
| Peer destinations users visit repeatedly on iPhone | A labeled system tab bar. Preserve each tab's route and state. | Tabs that act as commands, or a tab disappearing when its content is empty. |
| List-to-detail or a hierarchy | A navigation stack with familiar back behavior. On iPad or Mac, use a sidebar or split view when selection and detail benefit from simultaneous display. | Forcing a two-pane layout into a narrow iPad window or copying iPhone navigation unchanged to Mac. |
| A short, focused task that temporarily interrupts browsing | A system sheet with a meaningful title and a clear cancel or dismissal path. | Long workflows squeezed into a sheet, or dismissal that silently discards important edits. |
| A consequential action | A labeled system destructive action. Offer Undo when practical and confirm irreversible loss. | Swipe, long press, or color as the only way to discover the action or understand its effect. |
| Native text, controls, and surfaces | Semantic system colors, Dynamic Type text styles, appropriate SF Symbols, and system materials where the OS and task support them. | Recreating system chrome or imposing translucent surfaces on long-form content. Check availability for newer APIs and use a compatible native fallback. |
| A branded moment | Apply brand type or color to a meaningful area like a welcome headline or illustration. Keep controls recognizable and responsive to system settings. | Making every control custom or using brand colors that lose legibility in dark mode or increased contrast. |
| Motion for a transition or state change | Start with the system transition. Respect Reduce Motion and preserve visible final state and focus. | Parallax, repeated loops, or custom travel as a requirement for understanding or navigation. |
| Supporting Apple platforms beyond iPhone | Mac: menus, keyboard shortcuts and resizable windows. Watch: glanceable focused actions. TV: stable remote focus. Vision: readable, comfortable windows and system-supported input. | Reusing one layout across touch, pointer, remote focus, and spatial input without testing those modes. |

## Before delivery

- CHECK: test a small supported device, larger text including an accessibility size, dark appearance, and Reduce Motion. Content should reflow without truncating essential information.
- CHECK: VoiceOver labels, traits, reading order, and focus after navigation or modal dismissal. Important actions remain available without hidden gestures.
- CHECK: aim for 44 by 44 pt touch targets on iOS, and verify safe areas, keyboard behavior, and orientation or window-size changes the app supports.
- CHECK: check the official guidance for the relevant platform and component, and distinguish a simulator check from a physical-device test.

Official references: [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) · [Designing for iOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios) · [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) · [SF Symbols](https://developer.apple.com/sf-symbols/)
