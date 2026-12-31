[A–Z](../README.md) · [Choose a route](../START.md) · Mobile & games

# React Native

## A smooth offline event list

**Start here**  
Favorite row R12, scroll it out of view, insert a row at the top and return. Only R12 should remain marked.

Sketch each screen or frame. If a device or development kit is unavailable, use paper snapshots and a timeline of events.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/react-native) · [View PDF](../docs/print/react-native.pdf) · [Full-size diagram](../docs/charts/react-native.svg)

![React Native flowchart with twelve modules and four checkpoints](../docs/charts/react-native.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Build a row with a stable ID and accessible label. Draw what should happen when a saved item scrolls offscreen.

- **Design a row** — View · Text · Pressable
- **Describe item state** — Stable ID · Favorite flag · Accessible label
- **Sketch navigation** — List · Details · Back

**Checkpoint** Can you identify the row after inserting another item above it?

### 2 · Intermediate

Render a FlatList and keep favorite IDs outside individual rows. Test removal, reordering and empty state.

- **Build a list** — FlatList · Key extractor · Render item
- **Store favorites** — Shared state · Immutable update · Extra data
- **Persist choices** — Local storage · Load state · Recovery

**Checkpoint** Does R12 remain checked after scrolling away and back?

### 3 · Advanced

Compare two render windows on a representative device or with a trace table. Record blank areas, memory and response to taps.

- **Measure rendering** — Render window · Batch size · Initial items
- **Handle media** — Image sizing · Placeholder · Slow network
- **Test refresh** — New items · Reordered rows · Offline retry

**Checkpoint** Can you compare blank space with memory use at two window sizes?

### 4 · Expert

Introduce slow image loading and refresh while scrolling. Tune batching against interaction delays and check both supported platforms independently.

- **Profile platforms** — Android frame time · iOS frame time · Release build
- **Reduce changes** — Memoized rows · Stable callbacks · Layout hints
- **Check access** — Screen reader · Text scaling · Tap target

**Checkpoint** Can both platforms preserve favorites while refreshing under load?

## What to show

Record what happens before, during and after an interruption. Label any untested platform assumptions.

## Check your understanding

Why can a checkbox forget its value after a long scroll?

<details>
<summary>Compare your reasoning</summary>

Virtualized rows may unmount. Keep important state in the item data or an external store keyed by stable identity and pass changes through the list.

</details>

## Read further

- [React Native contributors · list performance](https://reactnative.dev/docs/optimizing-flatlist-configuration)
- [React team · state structure](https://react.dev/learn/choosing-the-state-structure)

**Continue with** [Android](android.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
