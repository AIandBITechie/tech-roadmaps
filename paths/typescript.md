[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# TypeScript

## A typed upload progress panel

**Start here**  
Try a success object with no identifier, then an error object with a message. Only the latter satisfies the expected shape.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

### 1 · Beginner

List four states for an upload and the fields each can use. Explain why a failed upload needs an error message.

### 2 · Intermediate

Model a discriminated union with a literal kind. Render each case after narrowing and check that success carries an ID.

### 3 · Advanced

Parse an unknown JSON value at the boundary. Reject malformed responses before passing typed data to the component.

### 4 · Expert

Add a paused state and an exhaustive check. Update all consumers and test backward compatibility with previously saved responses.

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
