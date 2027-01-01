# Launch Readiness

[![Installs on skills.sh](https://skills.sh/b/mint5auce/launch-readiness)](https://skills.sh/mint5auce/launch-readiness) · **v0.1.0** · [MIT licence](LICENSE) · [Install](#install) · [30 review topics](references/checks.md) · [Worked examples](#worked-examples)

Launch Readiness is an agent skill that compares what you promise users with what your product actually does.
Before you open a beta, submit to an app store or enter a new market, it tells you what can ship, what to hold back and how to verify each fix.

The pre-launch checklist covers privacy (including GDPR), licensing, subscriptions, consumer protection and app store requirements.
Use it to review apps, websites, SaaS products, command-line packages and connected products.
The skill assesses the UK, EU and US separately and gives no compliance certificate or legal opinion.

## Fictional example - a Stripe subscription

Loom Ledger is a fictional SaaS product.
The review compares its [advertised offer](tests/projects/stripe-saas/RELEASE.md) with its [proposed Stripe settings](tests/projects/stripe-saas/checkout.json).
No live checkout was used and nobody was charged.

| Check | Advertised offer | Proposed checkout |
| --- | --- | --- |
| Free trial | 14 days | 7 days |
| Billing | £12 a month | £144 a year |
| Cancellation | Online | Email support only |

Someone signing up on 15 January could face a first charge of **£144 on 22 January** instead of **£12 on 29 January**.
The review recommends **deferring sign-ups** until Loom Ledger aligns the offer and checkout and tests billing, cancellation and refunds in each market.

[Read the full report](examples/stripe-saas.md) · [Read the shareable summary](examples/stripe-saas.shareable.md)

## Install

### Using skills.sh

From your project directory, run the [skills.sh CLI](https://skills.sh/docs/cli) and select your agent if prompted.

```sh
npx skills add mint5auce/launch-readiness
```

To install for Codex only, use this command instead.

```sh
npx skills add mint5auce/launch-readiness -a codex
```

For a personal installation across all projects, add `-g` to either command.

### Manual installation for Codex

Download [launch-readiness-v0.1.0.zip](https://github.com/mint5auce/launch-readiness/releases/download/v0.1.0/launch-readiness-v0.1.0.zip) and extract the folder named `launch-readiness`.
Inspect its contents before installing.
The [release notes](https://github.com/mint5auce/launch-readiness/releases/tag/v0.1.0) include the ZIP's SHA-256 checksum.
You can also use the source folder containing `SKILL.md`.
Keep the scripts, references and agent metadata together.

For a personal install on macOS or Linux, run this from that folder.
The link points to your local copy, so leave the source folder in place.

```sh
mkdir -p "$HOME/.agents/skills"
destination="$HOME/.agents/skills/launch-readiness"
if [ -e "$destination" ] || [ -L "$destination" ]; then
  printf '%s\n' "An entry already exists. Check it before installing."
else
  ln -s "$PWD" "$destination"
fi
```

On Windows, copy the folder into `%USERPROFILE%\.agents\skills\launch-readiness`.
For one project, place it at `.agents/skills/launch-readiness` under that project instead.

### After installation

Use one installation per scope and avoid duplicate copies.
Start a fresh session in your project and select the `launch-readiness` skill in your agent.
In Codex, type `$launch-readiness` to select it.
See [Codex skill discovery](https://developers.openai.com/codex/skills/) for supported locations.

The review instructions work without Python.
The optional checkers use Python 3.9+ and its standard library.
The agent needs access to the release evidence and to current official guidance for any rules it verifies.
An offline review flags requirements it could not confirm.

## Ask for a review

Start with your product directory open.
Include your release channel, audience and markets when known.
The skill can work with source, representative files, packaged builds, supplied settings, test results and earlier assessments.
In agents other than Codex, select the skill and omit the `$launch-readiness` prefix below.

| Scope | Example prompt |
| --- | --- |
| Full | `$launch-readiness Review our free public beta for the UK, Ireland and California. Save a private report to reports/beta-1.md.` |
| Focused | `$launch-readiness Review only trial conversion, pricing and cancellation for our new monthly plan.` |
| Changes-only | `$launch-readiness Compare this build with reports/beta-1.md. Save the changes and every remaining action to reports/beta-2.md.` |
| Shareable | `$launch-readiness Give me a shareable summary of the review for an external partner. Keep it in chat.` |

Reports stay in chat unless you ask to save them.
Choose a private location outside published assets and version control.
A fresh full review creates the baseline.
For later comparisons, keep it and any intervening reports, including shorter or skipped reviews.
A shareable summary omits the private evidence register, so retain the private assessment for comparisons.

### What you get

The decision comes first.
The appendix separates observations from recommendations and records concrete fixes, how to retest, what was skipped and how each finding changed.
An unresolved question stays visible without becoming a claim of wrongdoing.
For example, evidence that an app includes a recording tells you which build needs permission.
An actual licence or permission record establishes what you may distribute.

Review is read-only by default.
The skill can run inspected local tests with synthetic data in isolation and read permitted published pages.
It does not submit forms, access private records or credentials, send messages, change production, publish a report or approve deployment.
A shareable draft still needs a person to check what is appropriate to disclose.

## Worked examples

All five projects and their data are fictional.
The examples and test inputs are in the source copy only.
They illustrate decisions based on the evidence and guidance available on the dates shown.

| Project | What to look for |
| --- | --- |
| [Personal site](examples/personal-site.md) | Proportionate full review of a page with no form or analytics |
| [Stripe subscription service](examples/stripe-saas.md) · [Shareable summary](examples/stripe-saas.shareable.md) | Trial length, billing interval and cancellation compared with the public offer |
| [Android app](examples/android-analytics.md) | A changes-only assessment across two earlier builds, including a skipped review |
| [Children’s learning app](examples/learning-app.md) · [Shareable summary](examples/learning-app.shareable.md) | Separate release decisions for offline lessons and a voice pilot |
| [Command-line utility](examples/offline-cli.md) | A full review with a small testable distribution and no commercial service |

## Check the report locally

From the source folder, try the examples below.
With the small distribution ZIP, substitute your own report paths.
The checker expects the [documented Markdown register](references/review.md).
Pass earlier registers oldest first.
Focused scopes use a two-digit topic or an exact finding ID.

```sh
python3 -B scripts/check_review.py examples/offline-cli.md
python3 -B scripts/check_review.py examples/stripe-saas.md --mode focused --scope 20 --scope 21 --scope 22 --scope 23 --scope 24 --scope 25
python3 -B scripts/check_review.py examples/android-analytics.md --mode changes-only --baseline tests/projects/android-analytics/build-40.md --baseline tests/projects/android-analytics/build-41.md
python3 -B scripts/check_shareable.py examples/stripe-saas.shareable.md
python3 -B scripts/check_sources.py
```

The report checker finds structural and continuity errors.
Always review the evidence and the recommendation yourself.
Use the [shareable report procedure](references/sharing.md) for private details and the [source register](references/sources.md) for dated source checks.
Only the optional `check_sources.py --online` command contacts the public reference sites.
It is separate from the agent's own release research.

## Development

See [Contributing](CONTRIBUTING.md) for tests, versioning, references and how to propose a change.
