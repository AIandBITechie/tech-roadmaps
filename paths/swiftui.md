[A–Z](../README.md) · [Choose a route](../START.md) · Mobile & games

# SwiftUI

## A settings preview with a working Cancel button

**Start here**  
Saved reminders are off. Switch them on in the edit sheet and cancel. Reopen the sheet and check that reminders are off.

Sketch each screen or frame. If a device or development kit is unavailable, use paper snapshots and a timeline of events.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/swiftui) · [View PDF](../docs/print/swiftui.pdf) · [Full-size diagram](../docs/charts/swiftui.svg)

![SwiftUI flowchart with twelve modules and four checkpoints](../docs/charts/swiftui.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw a parent view that owns settings and a child control that edits a value. Mark the source of truth.

- **Structure a view** — View body · Text · Toggle
- **Choose state** — Value · State property · Source of truth
- **Draw updates** — User event · State change · New body

**Checkpoint** Can you identify the single saved reminder value?

### 2 · Intermediate

Pass a binding for an immediate preview. Compare it with a read-only value passed to a label.

- **Connect a control** — Binding · Projected value · Parent view
- **Present editing** — Sheet · Local draft · Dismiss
- **Handle changes** — Save · Cancel · Reopen

**Checkpoint** Does canceling leave the saved reminder off?

### 3 · Advanced

Use a separate editable draft for a sheet that supports Cancel. Commit changes only on Save and test reopening.

- **Manage identity** — Stable IDs · View lifetime · State reset
- **Coordinate data** — Observation · Shared model · External update
- **Test accessibility** — Focus · VoiceOver · Dynamic Type

**Checkpoint** Can a reader tell when settings changed elsewhere?

### 4 · Expert

Handle an external settings update while the sheet is open. Define a conflict rule and test large text and keyboard focus.

- **Resolve conflicts** — Version · Merge choice · Overwrite warning
- **Persist safely** — Save error · Rollback · Retry
- **Test transitions** — Repeated presentation · App background · Interrupted save

**Checkpoint** Can an unsaved draft survive an external update without silent replacement?

## What to show

Record what happens before, during and after an interruption. Label any untested platform assumptions.

## Check your understanding

Why did Cancel fail to undo a toggle?

<details>
<summary>Compare your reasoning</summary>

A direct binding wrote through to the saved state. Bind the editing controls to a temporary draft and explicitly commit on Save.

</details>

## Read further

- [Apple Developer · SwiftUI data flow](https://developer.apple.com/documentation/swiftui/model-data)
- [Apple Developer · SwiftUI bindings](https://developer.apple.com/documentation/swiftui/binding)

**Continue with** [iOS](ios.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
