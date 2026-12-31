[A–Z](../README.md) · [Choose a route](../START.md) · Mobile & games

# iOS

## A reading log that survives app suspension

**Start here**  
Save entry B, open it, then remove B in a simulated sync. Restoring the previous screen should explain the missing record.

Sketch each screen or frame. If a device or development kit is unavailable, use paper snapshots and a timeline of events.

## Roadmap

### 1 · Beginner

Draw the list, detail and edit screens. Mark which information is a draft and which must persist after quitting.

### 2 · Intermediate

Build the navigation flow around stable record IDs. Save confirmed edits locally and provide a clear cancel path.

### 3 · Advanced

Test backgrounding during a save, reopening an existing entry and restoring a detail view whose record was deleted.

### 4 · Expert

Plan a migration from a single rating to multiple ratings. Test interrupted upgrades and accessibility at large text sizes using a simulator or paper traces.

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
