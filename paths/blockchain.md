[A–Z](../README.md) · [Choose a route](../START.md) · Languages & foundations

# Blockchain

## A local ledger that can roll back a provisional event

**Start here**  
Begin with 12 points. Block A adds 4. Its provisional child B subtracts 3. Replace B with C, which subtracts 5. The selected balance is 11.

Use a local toolchain or trace variables in a table by hand. Start with one normal input, one boundary and one empty case.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/blockchain) · [View PDF](../docs/print/blockchain.pdf) · [Full-size diagram](../docs/charts/blockchain.svg)

![Blockchain flowchart with twelve modules and four checkpoints](../docs/charts/blockchain.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Draw three numbered blocks with parent references and fictional points transfers. Trace balances in order.

- **Read a ledger** — Account · Transfer · Balance
- **Group events** — Block height · Parent reference · Event order
- **Trace state** — Opening balance · Credit · Debit

**Checkpoint** Can you compute the balance after each block?

### 2 · Intermediate

Build an in-memory reader that indexes events by block identifier and position. Reject duplicate processing.

- **Index events** — Block identity · Event position · Account key
- **Apply changes** — Validation · Ordered replay · Duplicate guard
- **Distinguish status** — Pending · Provisional · Finalized

**Checkpoint** Does replaying the same event leave the balance unchanged?

### 3 · Advanced

Replace the last provisional block with a different successor of the same parent. Rebuild balances from the common ancestor.

- **Resolve branches** — Competing blocks · Common ancestor · Selected history
- **Undo effects** — Reversal record · Checkpoint · Replay suffix
- **Update readers** — Correction notice · Version tag · Revised totals

**Checkpoint** Does replacing B with C produce 11 points?

### 4 · Expert

Compare snapshot recovery with full replay. Document which events a consumer may treat as final under your simulated rules.

- **Plan storage** — Snapshots · Event archive · Retention
- **Exercise recovery** — Interrupted replay · Snapshot age · Full comparison
- **Explain guarantees** — Finality rule · Latency · Trust assumptions

**Checkpoint** Can a fresh replay reproduce the selected history exactly?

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
