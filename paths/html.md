[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# HTML

## A registration form that explains its own errors

**Start here**  
Label the email field “Receipt email” and submit it blank. Make the corrective text reachable without a mouse and keep the chosen session.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/html) · [View PDF](../docs/print/html.pdf) · [Full-size diagram](../docs/charts/html.svg)

![HTML flowchart with twelve modules and four checkpoints](../docs/charts/html.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Write a page title, one main heading and a form. Associate every input with a persistent visible label.

- **Build a document** — Doctype · Language · Page title
- **Add structure** — Main region · Headings · Sections
- **Name controls** — Label · ID · Input name

**Checkpoint** Can a reader identify the email field after entering a value?

### 2 · Intermediate

Group attendance choices using a fieldset and legend. Select appropriate input types, names and a real submit button.

- **Choose inputs** — Email · Radio group · Submit button
- **Group choices** — Fieldset · Legend · Required fields
- **Trace submission** — Form action · Method · Name-value pairs

**Checkpoint** Do selected fields appear under the intended names?

### 3 · Advanced

Present a linked error summary and connect specific guidance to each invalid input. Keep previously entered values after correction.

- **Explain errors** — Summary link · Field description · Invalid state
- **Retain input** — Valid values · Server feedback · Correction
- **Navigate by key** — Tab order · Focus · Submit

**Checkpoint** Can a keyboard user fix the email without losing the session?

### 4 · Expert

Try keyboard-only use, enlarged text and a screen reader where available. Compare the submitted name-value pairs with the visible choices.

- **Check accessibility** — Screen reader · Zoom · Accessible name
- **Test robustness** — Scripts off · Slow response · Repeat submit
- **Review semantics** — Native controls · Validation limits · Server checks

**Checkpoint** Does the complete flow work without relying on placeholder text?

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Why can a visible input be absent from the submitted data?

<details>
<summary>Compare your reasoning</summary>

A successful control needs a name. Disabled controls and unchecked checkboxes are also normally omitted. Inspect the actual form data before blaming the server.

</details>

## Read further

- [W3C Web Accessibility Initiative · forms · Eric Eggert, Shadi Abou-Zahra and Brian Elton](https://www.w3.org/WAI/tutorials/forms/)
- [W3C WAI · page structure · Eric Eggert, Shadi Abou-Zahra and Brian Elton](https://www.w3.org/WAI/tutorials/page-structure/)
- [MDN contributors · form submission](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Sending_and_retrieving_form_data)

**Continue with** [CSS](css.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
