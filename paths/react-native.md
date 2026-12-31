[A–Z](../README.md) · [Choose a route](../START.md) · Mobile & games

# React Native

## A smooth offline event list

**Start here**  
Favorite row R12, scroll it out of view, insert a row at the top and return. Only R12 should remain marked.

Sketch each screen or frame. If a device or development kit is unavailable, use paper snapshots and a timeline of events.

## Roadmap

### 1 · Beginner

Build a row with a stable ID and accessible label. Draw what should happen when a saved item scrolls offscreen.

### 2 · Intermediate

Render a FlatList and keep favorite IDs outside individual rows. Test removal, reordering and empty state.

### 3 · Advanced

Compare two render windows on a representative device or with a trace table. Record blank areas, memory and response to taps.

### 4 · Expert

Introduce slow image loading and refresh while scrolling. Tune batching against interaction delays and check both supported platforms independently.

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
