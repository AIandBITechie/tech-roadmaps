[A–Z](../README.md) · [Choose a route](../START.md) · AI & automation

# OpenClaw

## An assistant limited to a fictional events calendar

**Start here**  
Pat may view public workshops. Sam may also view staff planning. A request in Pat’s session must never inherit Sam’s broader access.

Write a sample input and a correct answer before using a model. Play the role of the model with response cards if you have no account.

## Roadmap

### 1 · Beginner

Map the sender, channel, gateway, session and tool. List what each should be trusted to decide.

### 2 · Intermediate

On paper, grant a calendar lookup tool read access only. Keep file access, external sending and account changes out of scope.

### 3 · Advanced

Trace two fictional users making overlapping requests. Separate the histories and require approval for any proposed side effect.

### 4 · Expert

Review a simulated permissions change and a missing audit record. Specify when to suspend access, how to restore the previous configuration and what to retest.

## What to show

Save the cases, a baseline result, a changed result and one failure that still needs review.

## Check your understanding

A trusted sender forwards an untrusted note. Does the note inherit authority?

<details>
<summary>Compare your reasoning</summary>

No. Authenticate the sender and authorize actions separately. Treat forwarded text as data and enforce boundaries in tools even when the assistant proposes more.

</details>

## Read further

- [OpenClaw maintainers · security model](https://docs.openclaw.ai/gateway/security)
- [Anthropic · Erik S. and Barry Zhang, agent workflows](https://www.anthropic.com/research/building-effective-agents)
- [OWASP Foundation · threat modeling](https://owasp.org/www-community/Threat_Modeling)

**Continue with** [Cyber Security](cyber-security.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
