[A–Z](../README.md) · [Choose a route](../START.md)

# Frontend Performance practice

A large hero image, a sticky filter bar and slow search make a page uncomfortable to use. Choose a response at each step, then open the explanation.

## 1 · Cards jump when photos appear. Which change addresses the cause?

A. Reserve space using image dimensions or an aspect ratio

B. Increase the number of background requests

<details>
<summary>Reveal the answer</summary>

**A** — Space reserved before download reduces unexpected layout shift. Check the layout with delayed images and at narrow widths.

</details>

## 2 · Typing stalls on a long filter operation. What should you inspect?

A. Only the original HTML download size

B. Main-thread work between the input and the next paint

<details>
<summary>Reveal the answer</summary>

**B** — A fast download can still lead to a slow interaction. Profile the event, break up expensive work and measure responsiveness again.

</details>

## 3 · Which image should normally avoid deferred loading?

A. An image several screens down

B. The immediately visible image responsible for the main content paint

<details>
<summary>Reveal the answer</summary>

**B** — Deferring discovery of the largest initial element can delay the first useful view. Check the actual element in a performance trace.

</details>

**Your result**  
Count one point for each correct choice. Revisit every missed decision and describe one example where your original answer would fail.

## Reading and credits

- [web.dev · Philip Walton, Web Vitals](https://web.dev/articles/vitals)
- [MDN contributors · core web skills](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core)
- [W3C WAI · page structure · Eric Eggert, Shadi Abou-Zahra and Brian Elton](https://www.w3.org/WAI/tutorials/page-structure/)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
