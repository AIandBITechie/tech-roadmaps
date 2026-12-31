[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Blockchain

## A local ledger that can roll back a provisional event

**Start here**  
Begin with 12 points. Block A adds 4. Its provisional child B subtracts 3. Replace B with C, which subtracts 5. The selected balance is 11.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

### 1 · Beginner

Draw three numbered blocks with parent references and fictional points transfers. Trace balances in order.

### 2 · Intermediate

Build an in-memory reader that indexes events by block identifier and position. Reject duplicate processing.

### 3 · Advanced

Replace the last provisional block with a different successor of the same parent. Rebuild balances from the common ancestor.

### 4 · Expert

Compare snapshot recovery with full replay. Document which events a consumer may treat as final under your simulated rules.

## What to show

Include inputs, outputs and a short explanation of how the work grows as the input increases.

## Check your understanding

Can block height alone identify a payment?

<details>
<summary>Compare your reasoning</summary>

Two competing blocks can occupy the same height. Keep the block identity and event index, track the selected history and reconcile changes before publishing totals.

</details>

## Read further

- [Ethereum.org contributors · blocks](https://ethereum.org/en/developers/docs/blocks/)
- [Google SRE · Alejandro Forero Cuervo, edited by Sarah Chavis](https://sre.google/sre-book/handling-overload/)

**Continue with** [Data Engineer](data-engineer.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
