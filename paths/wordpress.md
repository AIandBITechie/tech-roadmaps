[A–Z](../README.md) · [Choose a route](../START.md) · Web & APIs

# WordPress

## An accessible local events directory

**Start here**  
Enter 2027-02-29 as an event date. The shape looks correct but the date does not exist. Test a valid date as well.

Use a local page or draw request and response cards. Label exactly what the person using the product should see.

## Roadmap

[Open interactive map](https://aiandbitechie.github.io/tech-roadmaps/#path/wordpress) · [View PDF](../docs/print/wordpress.pdf) · [Full-size diagram](../docs/charts/wordpress.svg)

![WordPress flowchart with twelve modules and four checkpoints](../docs/charts/wordpress.svg)

Follow each row from left to right. Try the project task and answer the checkpoint before continuing. If the answer is no, revisit that row and test the example again.

### 1 · Beginner

Distinguish content, theme presentation and plugin behavior. Sketch the title, date and location fields for one event.

- **Separate roles** — Content · Theme · Plugin
- **Model an event** — Title · Location · Date
- **Sketch navigation** — Archive · Detail · Empty list

**Checkpoint** Can you explain what should survive a theme change?

### 2 · Intermediate

Plan a custom post type and archive template. Validate dates against a documented format and display an empty state.

- **Register content** — Post type · Metadata · Admin form
- **Validate fields** — Required title · Calendar date · Allowed values
- **Render the archive** — Query order · Template loop · No results

**Checkpoint** Does the date rule reject February 29 in 2027?

### 3 · Advanced

For edits, require an appropriate capability, check request intent and escape each value for its output context. Use only a local test site or mock forms.

- **Protect edits** — Capability check · Request intent · Input validation
- **Display safely** — Text escaping · Attribute encoding · URL handling
- **Test interaction** — Keyboard path · Error text · Focus

**Checkpoint** Can an unauthorized edit be rejected independently of form validation?

### 4 · Expert

Simulate a theme switch and plugin upgrade. Verify URLs, event data and keyboard access survive, and rehearse restoration from an export.

- **Maintain content** — Export · Backup · Restore test
- **Rehearse changes** — Theme switch · Plugin update · Stable URL
- **Review quality** — Accessibility · Performance · Broken links

**Checkpoint** Can you restore the directory with its event dates and links intact?

## What to show

Keep a successful example and one failure with the visible recovery step. Include a reproduction checklist.

## Check your understanding

Why keep the event content type outside a theme?

<details>
<summary>Compare your reasoning</summary>

A site may change its appearance without changing its content model. A plugin can keep registration and behavior available across theme changes.

</details>

## Read further

- [WordPress contributors · data validation](https://developer.wordpress.org/apis/security/data-validation/)
- [PHP documentation team · PDO prepared statements](https://www.php.net/manual/en/pdo.prepared-statements.php)
- [OWASP · authorization checks](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

**Continue with** [SEO](seo.md)

**Mohith Reddy** · [Use and sharing](../USE.md) · [Credits](../CREDITS.md)
