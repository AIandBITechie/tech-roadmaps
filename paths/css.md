[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# CSS

## A project gallery readable at any width

**Start here**  
Try a 320-pixel viewport, a 40-character project code and a two-line translated label. No horizontal page scrolling should be necessary.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/css) · [View PDF](../docs/print/css.pdf) · [Full-size diagram](../docs/charts/css.svg)

![CSS flowchart with twelve modules and four checkpoints](../docs/charts/css.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Inspect how padding, borders and width affect one card. Give it a long title and a visible focus outline.

- **Read the cascade** — Selector · Specificity · Inheritance
- **Size a card** — Content · Padding · Box sizing
- **Style text** — Line height · Relative units · Wrapping

**Checkpoint** Can you explain the final width from the box model?

### 2 · Intermediate

Build flexible columns using Grid. Let content determine height and use a single column on narrow screens.

- **Arrange content** — Normal flow · Flexbox · Grid
- **Fit columns** — minmax · Auto-fit · Gap
- **Handle screens** — Media queries · Container queries · Logical properties

**Checkpoint** Can every card fit inside 320 pixels?

### 3 · Advanced

Test long unbroken words, enlarged text and right-to-left layout. Inspect the minimum size of the overflowing item.

- **Protect readability** — Min-content · Overflow-wrap · Long translations
- **Adapt inputs** — Focus visible · Hover alternatives · Target size
- **Preserve order** — Source order · Grid placement · Keyboard path

**Checkpoint** Can a keyboard user follow the same order as a sighted reader?

### 4 · Expert

Compare two layouts at narrow, medium and wide widths. Preserve logical keyboard order and reserve image space before loading.

- **Stabilize layout** — Aspect ratio · Font fallback · Reserved space
- **Scale styles** — Custom properties · Cascade layers · Component scope
- **Compare outcomes** — Zoom test · Layout shift · RTL reading

**Checkpoint** Does the gallery remain usable with enlarged text and long codes?

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Why can a fractional grid column still overflow?

<details>
<summary>Compare your reasoning</summary>

Its automatic minimum can reflect the longest unbreakable content. Allow the track or child to shrink and supply a wrapping strategy for long text.

</details>

## Read further

- [MDN contributors · grid layout](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout/Basic_concepts_of_grid_layout)
- [W3C WAI · page structure · Eric Eggert, Shadi Abou-Zahra and Brian Elton](https://www.w3.org/WAI/tutorials/page-structure/)
- [web.dev · Philip Walton, Web Vitals](https://web.dev/articles/vitals)

**Continue with** [HTML](html.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
