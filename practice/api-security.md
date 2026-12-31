[A–Z](../README.md) · [Choose a route](../START.md)

# API Security practice

A member can request a receipt by ID. The receipt contains an address and a private note. Choose a response at each step, then open the explanation.

## 1 · An authenticated reader asks for a receipt belonging to another account. What is the first control?

A. Check the requested record against that reader’s allowed scope

B. Use a longer, random receipt ID

<details>
<summary>Reveal the answer</summary>

**A** — Unpredictable IDs can reduce guessing. Authorization must still apply to the specific record and caller on every request.

</details>

## 2 · A UI hides the private note. What should the public API response contain?

A. The full record so the browser can choose

B. Only an explicit set of permitted fields

<details>
<summary>Reveal the answer</summary>

**B** — A hidden field in a response is still transferred. Shape the response for its audience and test the actual serialized fields.

</details>

## 3 · How should the team record a denied request?

A. Keep a correlation ID, decision and minimal audit metadata

B. Store the complete request including authorization headers

<details>
<summary>Reveal the answer</summary>

**A** — Record enough to investigate the decision without retaining credentials or unnecessary personal content. Use fictional accounts for access tests.

</details>

**Your result**  
Count one point for each correct choice. Revisit every missed decision and describe one example where your original answer would fail.

## Reading and credits

- [OWASP · REST security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- [OWASP · authorization checks](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [OWASP Foundation · threat modeling](https://owasp.org/www-community/Threat_Modeling)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
