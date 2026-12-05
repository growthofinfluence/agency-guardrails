<p align="center">
  <img src="docs/assets/banner.svg" alt="agency-guardrails: lint your marketing like you lint your code. Claude Code hooks, a CLI and a GitHub Action." width="100%">
</p>

<h3 align="center">Lint your marketing like you lint your code.</h3>

<p align="center">
  <b>agency-guardrails</b> is a free, open source linter that checks what AI agents write and run against business,
  legal, SEO and house style rules. It works as Claude Code hooks, a CLI and a GitHub Action, has zero dependencies,
  and stops conditional "free" claims, prices without VAT, leaked secrets and direct production deploys before they ship.
</p>

<p align="center">
  <a href="https://github.com/growthofinfluence/agency-guardrails/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/growthofinfluence/agency-guardrails/ci.yml?branch=main&style=for-the-badge&label=CI&color=0D1B4B&labelColor=F5A623" alt="CI status"></a>
  <a href="https://github.com/growthofinfluence/agency-guardrails/tags"><img src="https://img.shields.io/github/v/tag/growthofinfluence/agency-guardrails?sort=semver&style=for-the-badge&label=release&color=0D1B4B&labelColor=F5A623" alt="Latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/growthofinfluence/agency-guardrails?style=for-the-badge&color=0D1B4B&labelColor=F5A623" alt="MIT license"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.9%20to%203.13-0D1B4B?style=for-the-badge&labelColor=F5A623" alt="Python 3.9 to 3.13"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/dependencies-none-0D1B4B?style=for-the-badge&labelColor=F5A623" alt="No dependencies"></a>
  <br>
  <a href="https://growthofinfluence.com"><img src="https://img.shields.io/badge/built%20by-Growth%20Of%20Influence-0D1B4B?style=for-the-badge&labelColor=F5A623" alt="Built by Growth Of Influence"></a>
  <a href="https://chrisfountoulis.com"><img src="https://img.shields.io/badge/chrisfountoulis.com-visit-0D1B4B?style=for-the-badge&labelColor=F5A623" alt="chrisfountoulis.com"></a>
</p>

<p align="center">
  <a href="#60-second-quick-start">Quick start</a> ·
  <a href="#features">Rules</a> ·
  <a href="#claude-code">Claude Code</a> ·
  <a href="#github-action">GitHub Action</a> ·
  <a href="#configuration">Config</a> ·
  <a href="#methodology">Methodology</a> ·
  <a href="docs/rules.md">Rule reference</a>
</p>

Built by [Chris Fountoulis](https://chrisfountoulis.com) at [Growth Of Influence](https://growthofinfluence.com),
where it runs on the agency's own content and site code. A conditional "free" offer, a price with no VAT-inclusive
figure, a client named without consent, a secret in a draft, a hotfix pushed straight to the production server:
it catches each of these whether the author is an AI agent or a person.

> [!WARNING]
> **Not legal advice.** agency-guardrails is engineering tooling. Its rules are heuristics that make an agent, and
> then a person, stop and look before content ships. Passing them does not make copy compliant and failing one
> is not a legal finding.

## Contents

- [Demo](#demo)
- [60-second quick start](#60-second-quick-start)
- [Why this exists](#why-this-exists)
- [Features](#features)
- [How it works](#how-it-works)
- [Claude Code](#claude-code)
- [GitHub Action](#github-action)
- [Configuration](#configuration)
- [FAQ](#faq)
- [Troubleshooting](#troubleshooting)
- [Methodology](#methodology)
- [Roadmap](#roadmap)
- [Learn more and references](#learn-more-and-references)
- [Part of the Growth Of Influence open source family](#part-of-the-growth-of-influence-open-source-family)
- [Contributing](#contributing)
- [License](#license)
- [About](#about)

## Demo

<p align="center">
  <img src=".github/assets/demo.svg" alt="Terminal recording: guardrails check on a sample bakery page prints 9 errors and 6 warnings, including a conditional free claim, a price without VAT, an uptime promise and an em dash." width="100%">
</p>

Real output of `guardrails check examples/site/bad` (exit code 1, the sample site is wrong on purpose):

```text
examples/site/bad/bakery-website-speed.html
  5:3      warn   GR-SEO-002  Focus keyword 'bakery website speed' is missing from the title
  6:3      warn   GR-SEO-002  Focus keyword 'bakery website speed' is missing from the meta description
  12:3     warn   GR-SEO-001  Opening paragraph starts with filler ('in today's'): lead with the answer
  18:29    error  GR-STY-001  Banned character U+2014 (em dash) written as &mdash;
  18:83    warn   GR-STY-002  Banned phrase 'utilize': use 'use'
  19:3     error  GR-EU-004   'Northwind Fitness' is named but has no consent record in consent/approved.txt
  20:3     error  GR-EU-004   Image appears to show 'Northwind Fitness' (logo or photo) without a consent record
  20:3     error  GR-SEO-004  Image /images/northwind-fitness-logo.png has no alt text
  23:12    error  GR-EU-001   'free' appears next to a payment or condition (only pay): a conditional free claim
  23:45    error  GR-EU-002   Price €15 has no VAT-inclusive figure next to it; at 24% VAT show €18.60 incl. VAT
  24:23    error  GR-EU-003   '99.9% uptime' promises an uptime percentage
  24:40    error  GR-EU-003   '24/7' promises 24/7 availability
  24:67    error  GR-EU-003   'guaranteed' promises a guarantee
  25:15    warn   GR-SEO-005  Link to https://web.dev/articles/vitals opens a new tab without rel="noopener"
  27:3     warn   GR-SEO-003  FAQ section 'FAQ' has no FAQPage JSON-LD

examples/site/bad/care-plans.md
  2:1      warn   GR-SEO-002  Focus keyword 'website care plan' is missing from the title
  3:1      warn   GR-SEO-002  Focus keyword 'website care plan' is missing from the meta description
  7:1      warn   GR-SEO-002  Focus keyword 'website care plan' is missing from the H1
  9:1      warn   GR-SEO-001  Opening paragraph starts with filler ('have you ever'): lead with the answer
  9:1      warn   GR-SEO-001  Opening sentence is a question: answer it instead
  9:1      warn   GR-SEO-001  Opening paragraph is only 11 words: too thin to stand alone as the answer
  9:1      warn   GR-SEO-002  Focus keyword 'website care plan' is missing from the first paragraph
  11:25    warn   GR-STY-002  Banned phrase 'game-changer': use 'a plain description of what it does'
  11:70    error  GR-EU-002   Price 49 EUR has no VAT-inclusive figure next to it; at 24% VAT show 60.76 EUR incl. VAT
  13:1     error  GR-SEO-004  Image /images/care-plan-dashboard.png has no alt text

2 files checked, 11 errors, 14 warnings
```

Inside Claude Code the same findings reach the agent the moment it writes the file, and a risky command never runs:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "agency-guardrails blocked this Bash call:\n- GR-DEP-001 (error): BLOCKED: scp copies files onto a protected target (deploy@prod.example.com:/srv/www/acme-bakery/public_html/). Make the change on a branch and open a pull request; let the reviewed merge deploy it. ..."
  }
}
```

## 60-second quick start

Python 3.9 or newer, no other dependencies. Every command below was run as written.

```bash
pipx install git+https://github.com/growthofinfluence/agency-guardrails   # or: pip install git+https://github.com/growthofinfluence/agency-guardrails
guardrails --version                    # guardrails 0.2.0
git clone https://github.com/growthofinfluence/agency-guardrails && cd agency-guardrails
guardrails check examples/site/bad      # a page an agent wrote: exits 1 with findings
guardrails check examples/site/fixed    # the same page, fixed: exits 0
```

In your own project:

```bash
guardrails init          # writes a commented guardrails.toml and a consent registry
guardrails check .       # text, --format json, --format sarif or --format github
echo "Our new offer" | guardrails check --stdin-filename draft.md -   # check text before it is a file
```

Adopting the rules on a large existing site? Record today's findings once, then fail only on new ones:

```bash
guardrails check . --write-baseline guardrails-baseline.json   # commit this file
guardrails check . --baseline guardrails-baseline.json         # old findings hidden, new ones fail
```

The baseline matches findings by file, rule and matched text, not by line, so edits that move text do not bring
old findings back. Delete entries as you fix them.

> [!TIP]
> Run `guardrails explain GR-EU-002` for the rationale, the fix and the primary source of any rule, right in the
> terminal.

## Why this exists

At [Growth Of Influence](https://growthofinfluence.com) AI agents write and ship a lot of content and site code:
articles, landing pages, offers, pricing tables, deploys. Code has linters, type checkers and CI. Copy had a
human reviewer who was not always in the loop.

The rules in this repository came from real near misses in that production work:

| Near miss | What could have gone wrong | Rule that now catches it |
| --- | --- | --- |
| An agent-written offer described a website build as "free" while a monthly hosting plan paid for it | EU consumer law lists this as unfair in all circumstances | `GR-EU-001` |
| A price shown to consumers with no VAT-inclusive figure next to it | Consumer price rules require the final price | `GR-EU-002` |
| An agent "fixed" a page by editing the production server directly | The repository and the live site drifted apart | `GR-DEP-001` to `003` |

Each became a written house rule, then a hook, then a rule pack. The pricing logic behind the first case is the
kind of thing agencies publish on a page like our [website hosting plans](https://growthofinfluence.com/website-hosting/),
where one careless word changes the legal meaning of the offer.

The public Claude Code hook collections we found enforce code rules (formatting, tests, dangerous shell
commands). None of them enforce the business and legal rules of the content itself. That is the gap this fills.

## Features

| Pack | Rules | Catches |
| --- | --- | --- |
| `eu-marketing` | GR-EU-001 to 004 | Conditional "free" claims (Directive 2005/29/EC, Annex I point 20), prices without a VAT-inclusive figure with a configurable VAT rate and a consistency check (Directive 98/6/EC), uptime SLA, guarantee and 24/7 wording, client names or logos without an entry in your consent registry |
| `aeo-seo` | GR-SEO-001 to 005 | Answer in the first 50 to 70 words, focus keyword in title, H1, first paragraph and meta description, FAQ sections with matching FAQPage JSON-LD, image alt text, `target=_blank` without `rel="noopener"` |
| `house-style` | GR-STY-001 to 002 | Banned characters (em and en dash by default, including `&mdash;` entities) and banned words with suggested replacements; quotations are exempt so a quote is never silently edited |
| `secrets` | GR-SEC-001 to 003 | AWS, GitHub, Anthropic, OpenAI, Stripe, Slack and Google tokens, private key blocks, high-entropy values assigned to credential names; `guardrails redact` scrubs them from any text |
| `deploy-safety` | GR-DEP-001 to 003 | scp, rsync, ssh and local writes to protected hosts or paths, edits to protected files, force pushes and direct pushes to protected branches; every block says "open a pull request" |

Every rule carries a rationale, a fix and a citation to the primary source. See the full
[rule reference](docs/rules.md) or run `guardrails explain GR-EU-002`. The `aeo-seo` pack encodes the same
answer-first structure we track across the vendors in our
[AI search optimization market map](https://growthofinfluence.com/ai-search-optimization-companies/).

### All rules

This table is generated from the rule registry, so it cannot drift from the code.

<!-- rules-table:start (generated by scripts/gen_rules_doc.py, do not edit by hand) -->
| Rule | Severity | Checks | Runs on | Source |
| --- | --- | --- | --- | --- |
| `GR-DEP-001` | error | Direct write to a protected host or path | tool call (PreToolUse) | [source](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) |
| `GR-DEP-002` | error | Edit to a protected file | tool call (PreToolUse) | [source](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) |
| `GR-DEP-003` | error | Push straight to a protected branch | tool call (PreToolUse) | [source](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) |
| `GR-EU-001` | error | Conditional 'free' claim | markdown, html, text | [source](https://eur-lex.europa.eu/eli/dir/2005/29/oj) |
| `GR-EU-002` | error | Price without a VAT-inclusive figure | markdown, html, text | [source](https://eur-lex.europa.eu/eli/dir/1998/6/oj) |
| `GR-EU-003` | error | Uptime SLA, guarantee or 24/7 wording | markdown, html, text | [source](https://eur-lex.europa.eu/eli/dir/2005/29/oj) |
| `GR-EU-004` | error | Client name or logo without a consent record | markdown, html, text | [source](https://eur-lex.europa.eu/eli/dir/2005/29/oj) |
| `GR-SEC-001` | error | Provider API key or token | * | [source](https://docs.github.com/en/code-security/secret-scanning/introduction/supported-secret-scanning-patterns) |
| `GR-SEC-002` | error | Private key block | * | [source](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) |
| `GR-SEC-003` | warn | Hard-coded secret assignment | * | [source](https://cwe.mitre.org/data/definitions/798.html) |
| `GR-SEO-001` | warn | Answer in the first 50 to 70 words | markdown, html | [source](https://developers.google.com/search/docs/appearance/ai-features) |
| `GR-SEO-002` | warn | Focus keyword in title, H1, first paragraph and meta description | markdown, html | [source](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) |
| `GR-SEO-003` | warn | FAQ section without matching FAQPage JSON-LD | markdown, html | [source](https://developers.google.com/search/docs/appearance/structured-data/faqpage) |
| `GR-SEO-004` | error | Image without alt text | markdown, html | [source](https://www.w3.org/WAI/WCAG21/Understanding/non-text-content.html) |
| `GR-SEO-005` | warn | target=_blank link without rel="noopener" | markdown, html | [source](https://html.spec.whatwg.org/multipage/links.html#link-type-noopener) |
| `GR-STY-001` | error | Banned character | markdown, html, text | [source](https://www.unicode.org/charts/PDF/U2000.pdf) |
| `GR-STY-002` | warn | Banned word or phrase | markdown, html, text | [source](https://developers.google.com/style/word-list) |
<!-- rules-table:end -->

<details>
<summary><b>More features</b></summary>

- **Offset-exact findings** for HTML and Markdown: markup, code blocks, URLs and front-matter keys are ignored,
  entities are decoded and every finding points at the original line and column.
- **Three ways to silence a finding:** `[[guardrails.ignore]]` by path, `guardrails-ignore: GR-XXX reason` on a
  line, or `guardrails-ignore-file: GR-XXX` for a file.
- **Outputs:** text, JSON, SARIF 2.1.0 for code scanning, GitHub annotations for pull requests.
- **Custom rules** as plain Python classes, loaded with `plugins = ["my_rules.py"]`. See
  [writing rules](docs/writing-rules.md).
- **Zero dependencies.** Standard library only, Python 3.9 to 3.13, with a built-in TOML fallback for 3.9 and 3.10.

</details>

## How it works

<p align="center">
  <img src="docs/assets/flow.svg" alt="Diagram: one guardrails.toml feeds one rule engine that runs as Claude Code hooks, the guardrails CLI and the GitHub Action." width="100%">
</p>

<details>
<summary><b>Step by step inside a Claude Code session</b></summary>

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#0D1B4B','primaryTextColor':'#ffffff','primaryBorderColor':'#F5A623','lineColor':'#F5A623','secondaryColor':'#FFF4E0','tertiaryColor':'#ffffff'}}}%%
flowchart LR
    A[Agent tool call] --> B{PreToolUse<br/>action rules<br/>+ secrets}
    B -- deny + reason --> A
    B -- allow --> C[File written]
    C --> D[PostToolUse<br/>lint the file]
    D -- findings --> A
    A --> E{Stop<br/>re-check changed files}
    E -- errors left --> A
    E -- clean --> F[Pull request]
    F --> G[GitHub Action<br/>annotations + SARIF]
    G --> H[Human review and merge]
```

</details>

One engine, one config, four entry points: the CLI, the three Claude Code hooks, the GitHub Action and a
pre-commit hook. A rule written once runs in all of them.

## Claude Code

Install as a plugin (needs `python3` 3.9+ on the PATH, nothing else):

```text
/plugin marketplace add growthofinfluence/agency-guardrails
/plugin install agency-guardrails@agency-guardrails
```

Or in one step from a terminal: `claude plugin install agency-guardrails --marketplace growthofinfluence/agency-guardrails`.

<details>
<summary><b>Or wire the CLI into <code>.claude/settings.json</code></b></summary>

```json
{
  "hooks": {
    "PreToolUse": [{ "matcher": "Bash|Write|Edit|MultiEdit|NotebookEdit",
                     "hooks": [{ "type": "command", "command": "guardrails hook pre-tool-use" }] }],
    "PostToolUse": [{ "matcher": "Write|Edit|MultiEdit|NotebookEdit",
                      "hooks": [{ "type": "command", "command": "guardrails hook post-tool-use" }] }],
    "Stop": [{ "hooks": [{ "type": "command", "command": "guardrails hook stop" }] }]
  }
}
```

</details>

| Hook | Answers with |
| --- | --- |
| `PreToolUse` | `permissionDecision: "deny"` and a reason the model reads |
| `PostToolUse` | `decision: "block"` for errors, `additionalContext` for warnings |
| `Stop` | `decision: "block"` while errors remain; honours `stop_hook_active` |

> [!NOTE]
> On their own errors the hooks exit 1 and fail open: a broken config shows up in the transcript instead of
> freezing a working session. Details in [docs/claude-code.md](docs/claude-code.md).

### pre-commit

```yaml
repos:
  - repo: https://github.com/growthofinfluence/agency-guardrails
    rev: v0.2.0
    hooks:
      - id: guardrails
```

## GitHub Action

```yaml
- uses: actions/checkout@v7
- uses: growthofinfluence/agency-guardrails@v0.2.0
  with:
    paths: content site
    upload-sarif: "true"   # needs permissions: security-events: write
```

Findings appear as annotations on the pull request diff and as a table in the job summary. See
[docs/github-action.md](docs/github-action.md) and [examples/workflow.yml](examples/workflow.yml).

## Configuration

`guardrails init` writes a commented starter. The essentials:

```toml
[guardrails]
packs = ["eu-marketing", "aeo-seo", "house-style", "secrets", "deploy-safety"]
disable = ["GR-SEO-001"]
fail_on = "error"

[[guardrails.ignore]]
path = "legal/**"
rules = ["GR-STY-*"]

[eu-marketing]
vat_rate = 24
watch_names = ["Acme Bakery"]             # names to watch; nothing is hardcoded
consent_registry = "consent/approved.txt" # one approved name per line

[house-style]
banned_chars = ["\u2014", "\u2013"]       # escapes, so the config itself stays clean
banned_words = ["utilize => use"]

[deploy-safety]
protected_hosts = ["prod.example.com"]
protected_globs = ["dist/**"]
block_direct_push = true

[rules.GR-EU-002]
severity = "warn"
```

> [!IMPORTANT]
> Unknown keys, packs, rules and options are rejected with the list of valid ones. A typo in `guardrails.toml`
> fails loudly instead of silently switching a rule off.

The config is discovered by walking up from the first path checked (`guardrails.toml`, `.guardrails.toml` or
`guardrails.json`).

## FAQ

### What is agency-guardrails?

A zero dependency Python tool that lints the content and the actions of AI agents against business, legal, SEO
and house style rules. It runs as Claude Code hooks, a CLI, a pre-commit hook and a GitHub Action.

### Is it legal advice?

No. The rules are heuristics with a primary source each, meant to make an agent and then a person stop and look.
A clean run means no rule matched, not that copy is compliant.

### Do I need Claude Code to use it?

No. The CLI, the pre-commit hook and the GitHub Action work on any Markdown, HTML or text files. The hooks are
the extra layer that reaches an agent while it works.

### Can I add my own rules?

Yes. A rule is a small Python class loaded with `plugins` in `guardrails.toml`. See
[writing rules](docs/writing-rules.md) and the step by step [how to add a rule](docs/writing-rules.md#how-to-add-a-rule).

### Does it send my content anywhere?

No. It runs locally, uses only the standard library and makes no network calls.

### How do I silence one finding?

Add `guardrails-ignore: GR-XXX reason` on the line, a `[[guardrails.ignore]]` path entry in the config, or
`guardrails-ignore-file: GR-XXX` in the file. Prefer fixing the text.

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| `guardrails: command not found` | Install with `pipx install git+https://github.com/growthofinfluence/agency-guardrails` and make sure the pipx bin directory is on your PATH, or run `python3 -m agency_guardrails` |
| The config is rejected with a list of valid keys | A key, pack or rule id is misspelled. This is on purpose: use `guardrails rules` for the valid ids |
| A finding you accept keeps failing CI | Use `--baseline` to record it, or an ignore with a reason. Do not lower `fail_on` for the whole repo |
| The sample `bad` site fails inside this repo's own check | It is excluded in `guardrails.toml` because it is wrong on purpose |
| A Claude Code hook seems silent | Hooks fail open on their own errors and print them in the transcript. Run `guardrails hook stop` by hand and read [docs/claude-code.md](docs/claude-code.md) |
| `docs/rules.md` or the README rules table is stale in CI | Run `python scripts/gen_rules_doc.py` and commit the result |

## Methodology

How the rules were built and how we know they work. The full write-up is in
[docs/methodology.md](docs/methodology.md).

| Question | Answer |
| --- | --- |
| Where do the rules come from? | Real near misses in agent-written content and deploys at Growth Of Influence, each one written down as a house rule before it became code |
| What backs each rule? | A primary source: EU directives on EUR-Lex, Google Search Central, W3C WCAG, the WHATWG HTML standard, NIST, OWASP, MITRE CWE and GitHub docs. The registry refuses a rule without an https citation |
| How is each rule tested? | Positive and negative tests for every rule, plus a sample site that must fail in `bad/` and pass in `fixed/` |
| Where does it run? | CI on Python 3.9, 3.10, 3.11, 3.12 and 3.13, the GitHub Action run both ways on the sample site and the CLI checking this repository on every push |
| What are the limits? | Pattern heuristics in English, not a legal review. A clean run means no rule matched |

## Roadmap

- Publish to PyPI so `pipx install agency-guardrails` works without a git URL.
- Autofix for the mechanical findings (banned characters, `rel="noopener"`, VAT-inclusive figures).
- Phrase lists for more EU languages in the `eu-marketing` pack, starting with Greek, German and French.
- A `--changed` mode that checks only the lines a pull request touches.

## Learn more and references

**From Growth Of Influence**

- [Answer engine optimization in 2026](https://growthofinfluence.com/aeo-answer-engine-optimization-2026/): the AEO rules this tool enforces
- [Google AI Overviews in 2026](https://growthofinfluence.com/google-ai-overviews-2026/)
- [Why a fully optimized website matters](https://growthofinfluence.com/why-a-fully-optimized-website-matters/)
- [SEO services](https://growthofinfluence.com/seo/) and the [Search Engine](https://growthofinfluence.com/search-engine/), the agentic SEO system that runs these checks
- [AI agents in marketing, 2026](https://growthofinfluence.com/ai-agents-marketing-2026/)

**Pairs with** [agency-os](https://github.com/growthofinfluence/agency-os): a shared company vault for Claude Code, so every session starts knowing the company. agency-os remembers how the company works, agency-guardrails stops an agent from breaking those rules. Both live in the [growthofinfluence GitHub organization](https://github.com/growthofinfluence).

**Primary sources behind the rules**

- [Directive 2005/29/EC on unfair commercial practices](https://eur-lex.europa.eu/eli/dir/2005/29/oj)
- [Directive 2002/58/EC on privacy and electronic communications](https://eur-lex.europa.eu/eli/dir/2002/58/oj)
- [Regulation (EU) 2016/679 (GDPR)](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [Google Search Central: SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- [Google Search Central: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)

**Built on** [Claude Code hooks](https://code.claude.com/docs/en/hooks), [Claude Code plugins](https://code.claude.com/docs/en/plugins), [GitHub Actions](https://docs.github.com/en/actions) and [pre-commit](https://pre-commit.com/).

**Cite it:** see [CITATION.cff](CITATION.cff), or use GitHub's "Cite this repository" button.
**More open source:** [github.com/growthofinfluence](https://github.com/growthofinfluence)

## Part of the Growth Of Influence open source family

| Project | What it does |
| --- | --- |
| [agency-guardrails](https://github.com/growthofinfluence/agency-guardrails) | This repository: stops agents from shipping legal, SEO and house style mistakes |
| [agency-os](https://github.com/growthofinfluence/agency-os) | A shared company vault for Claude Code, so every session starts knowing the company |
| [ai-search-market-map](https://github.com/growthofinfluence/ai-search-market-map) | The data behind our AI search optimization market map (publishing soon) |

All of it lives in the [growthofinfluence GitHub organization](https://github.com/growthofinfluence).

## Contributing

Issues and pull requests are welcome, especially false positives (with the smallest text that triggers them) and
new rules with a primary source. Read [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md). Report security issues privately as described in [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE). Engineering tooling, not legal advice.

## About

agency-guardrails is built and maintained by [Chris Fountoulis](https://chrisfountoulis.com), founder of
[Growth Of Influence](https://growthofinfluence.com), a digital marketing agency in Thessaloniki. AI agents write
the first draft there and these guardrails decide what reaches a human reviewer. If you want to run the same
setup in your own agency, [book a call](https://growthofinfluence.com/book-a-call/).

<p align="center">
  <img src=".github/assets/footer.svg" alt="agency-guardrails footer: Growth Of Influence" width="100%">
</p>

<p align="center">
  Built by <a href="https://chrisfountoulis.com">Chris Fountoulis</a> at
  <a href="https://growthofinfluence.com">Growth Of Influence</a> ·
  <a href="https://github.com/growthofinfluence">GitHub</a>
</p>
