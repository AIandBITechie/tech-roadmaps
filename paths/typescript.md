[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# TypeScript

## A typed upload progress panel

**Start here**  
Try a success object with no identifier, then an error object with a message. Only the latter satisfies the expected shape.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/typescript) · [View PDF](../docs/print/typescript.pdf) · [Full-size diagram](../docs/charts/typescript.svg)

![TypeScript flowchart with twelve modules and four checkpoints](../docs/charts/typescript.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

List four states for an upload and the fields each can use. Explain why a failed upload needs an error message.

- **Describe values** — Primitive types · Objects · Optional fields
- **Represent uploads** — Idle · Uploading · Success or failure
- **Identify boundaries** — Unknown JSON · Expected fields · Error shape

**Checkpoint** Can you explain why a failed upload needs its own message?

### 2 · Intermediate

Model a discriminated union with a literal kind. Render each case after narrowing and check that success carries an ID.

- **Define alternatives** — Literal types · Discriminated union · Type alias
- **Narrow safely** — typeof · Property guard · Switch
- **Render a panel** — Progress · Success ID · Failure copy

**Checkpoint** Can rendering a success safely access its required ID?

### 3 · Advanced

Parse an unknown JSON value at the boundary. Reject malformed responses before passing typed data to the component.

- **Validate data** — Unknown input · Runtime checks · Typed result
- **Handle invalid cases** — Absent ID · Wrong type · Unknown status
- **Strengthen the project** — Strict null checks · Compiler diagnostics · Test fixtures

**Checkpoint** Does a success payload with no identifier fail before rendering?

### 4 · Expert

Add a paused state and an exhaustive check. Update all consumers and test backward compatibility with previously saved responses.

- **Extend the state** — Paused case · Exhaustiveness · Never type
- **Maintain consumers** — Saved data · Migration · Backwards compatibility
- **Check the change** — Type tests · Runtime tests · Build gate

**Checkpoint** Will the compiler reveal which views still miss the paused state?

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Does asserting a response as UploadResult validate the network payload?

<details>
<summary>Compare your reasoning</summary>

A type assertion changes the compiler’s view. Validate the runtime shape before trusting it, including the discriminator and the fields required by that branch.

</details>

## Read further

- [Microsoft · TypeScript narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)
- [MDN contributors · promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)

**Continue with** [Angular](angular.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
