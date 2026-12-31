[A–Z](../README.md) · [Choose a route](../START.md) · Mobile & games

# iOS

## A reading log that survives app suspension

**Start here**  
Save entry B, open it, then remove B in a simulated sync. Restoring the previous screen should explain the missing record.

Sketch each screen or frame. If a device or development kit is unavailable, use paper snapshots and a timeline of events.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/ios) · [View PDF](../docs/print/ios.pdf) · [Full-size diagram](../docs/charts/ios.svg)

![iOS flowchart with twelve modules and four checkpoints](../docs/charts/ios.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw the list, detail and edit screens. Mark which information is a draft and which must persist after quitting.

- **Plan the flow** — List · Detail · Editor
- **Model a record** — Stable ID · Value types · Optional rating
- **Separate state** — Draft · Confirmed entry · Navigation

**Checkpoint** Can canceling a draft leave the original book intact?

### 2 · Intermediate

Build the navigation flow around stable record IDs. Save confirmed edits locally and provide a clear cancel path.

- **Build navigation** — NavigationStack · Route value · Detail lookup
- **Persist records** — Local storage · Save error · Fetch request
- **Design feedback** — Progress · Retry · Empty list

**Checkpoint** Can a saved entry be reopened after a fresh launch?

### 3 · Advanced

Test backgrounding during a save, reopening an existing entry and restoring a detail view whose record was deleted.

- **Trace lifecycle** — Active · Background · Termination
- **Restore state** — Selected ID · Missing item · Fallback
- **Work asynchronously** — Task ownership · Cancellation · Main actor

**Checkpoint** Does restoring a deleted book show a useful recovery path?

### 4 · Expert

Plan a migration from a single rating to multiple ratings. Test interrupted upgrades and accessibility at large text sizes using a simulator or paper traces.

- **Evolve storage** — Schema version · Rating migration · Validation
- **Test accessibility** — Dynamic Type · VoiceOver · Hit target
- **Rehearse release** — Interrupted migration · Backup · Rollback plan

**Checkpoint** Can older reading records survive a migration interrupted halfway?

## What to show

Record what happens before, during and after an interruption. Label any untested platform assumptions.

## Check your understanding

Should a navigation path store the row number of a book?

<details>
<summary>Compare your reasoning</summary>

Sorting or deleting another row can change the number. Persist a stable book ID and handle absence when the view is restored.

</details>

## Read further

- [Apple Developer · managing app state](https://developer.apple.com/documentation/swiftui/managing-user-interface-state)
- [Swift project · concurrency](https://docs.swift.org/swift-book/LanguageGuide/Concurrency.html)

**Continue with** [Design System](design-system.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
