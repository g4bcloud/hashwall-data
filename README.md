# hashwall-data

The open side of **Hashwall**, an iPhone call blocker: the public spam lists, the pipeline that
builds them from community reports, and the legal pages. The Hashwall app itself is closed source.

Everything that decides which numbers end up on the community list is in this repository, so
anyone can check how a number got there.

## Status

Early development, not yet on the App Store. The community list is currently empty: it only
fills once the reporting path below actually accepts reports from the general public, which it
doesn't yet.

## What's here

| Path | What it is |
|---|---|
| `data/blocklist.json` | The default community list (numbers with at least 3 distinct reports) |
| `data/report-counts.json` | Every reported number and its distinct-reporter count, so the app can offer a 1- or 2-report threshold |
| `data/allowlist.json` | Numbers that must never be blocked, regardless of reports |
| `data/allowlist.json` | Numbers that are never added, however many reports they get |
| `data/catalog.json` | The "recommended lists" shown in the app |
| `data/lists/` | Lists maintained here |
| `reports/` | Spam reports, one small file per report (see *Privacy*) |
| `scripts/` | The intake and tally scripts, with tests |
| `.github/workflows/` | The automation that runs them |
| `docs/` | Privacy Policy, Terms, and the list format (published with GitHub Pages) |

## How a number joins the community list

1. A report arrives (see *Reporting*) and is validated by `scripts/ingest_report.py`.
2. `scripts/tally.py` counts **distinct reporters** per number. At **3 distinct reporters** the
   number is added to `data/blocklist.json`, unless it is in `data/allowlist.json`.
   It also writes `data/report-counts.json`, which includes every reported number and its count.
   The app's default threshold is 3 reports, and a user can lower it to 1 or 2 in Settings.
3. The app downloads `data/blocklist.json` and `data/report-counts.json` through jsDelivr.

A reporter counts once per number, however many times they report it. Numbers on the allow list
are never added. This is not abuse-proof: someone can fake reporter ids. The threshold and the
allow list limit the damage, and the whole process is visible here.

## Publish your own list

Anyone can publish a list for Hashwall users to follow: a text, JSON or CSV file at an `https://`
address. See [docs/list-format.md](docs/list-format.md). Lists can only block numbers, and a
user's own Allow list always overrides them.

To suggest a list for the in-app catalog, open an issue or a pull request that edits
`data/catalog.json`. Describe any risk of blocking legitimate callers in the `caution` field.

## US FCC list

`data/lists/us-fcc-unwanted-calls.txt` is built from the FCC's
[Consumer Complaints Data - Unwanted Calls](https://opendata.fcc.gov/Consumer/Consumer-Complaints-Data-Unwanted-Calls/vakf-fz8e/about_data).
It contains US numbers with at least 3 complaint records in a rolling 12-month window, and the
workflow rebuilds it weekly. Numbers drop off when they no longer meet that threshold.

The FCC does not verify these complaints, and caller ID can be spoofed. The threshold reduces
false positives but cannot remove them. The repository allowlist is applied before publishing.
The FCC data is [Public Domain U.S. Government](https://www.usa.gov/government-works).

## Reporting

The app opens a pre-filled GitHub Issue (labelled `spam-report`) instead of holding a GitHub
token itself. Anyone with a GitHub account can open a public issue on this repository. The
pre-filled link, however, asks GitHub to apply the `spam-report` label, and only people with
permission to label issues can have that applied. GitHub's documentation says a link that
requests a label you can't apply returns a 404 for the whole request
([GitHub's docs](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue#creating-an-issue-from-a-url-query)).
We haven't tested that from a non-collaborator account yet. Because `ingest.yml` only processes
Issues that carry the label, reports from the app don't reach the tally. Fixing
that needs either a trigger that doesn't depend on a label, or the planned small server that
files reports on the person's behalf.

## Privacy

This repository is public, so reports are stored in a reduced form: the reported number, a
**one-way hash** of the reporter's random install id (never the id itself), the **day** of the
report, not the time, and an optional reason chosen from a fixed list (telemarketing or robocall,
scam or fraud, betting or gambling, political, survey, or general spam). Free text is never stored. See [docs/privacy.md](docs/privacy.md).

Do not report numbers that belong to people you know. To ask for a number to be removed or
protected, open an issue; allow-list entries are never added to the community list.

## Development

```bash
python3 scripts/test_tally.py     # list promotion rules
python3 scripts/test_ingest.py    # report intake and privacy rules
python3 scripts/tally.py --root . --check   # would the published list data change?
```

Only the Python standard library is used, so the scripts run on a bare GitHub Actions runner.

## Licence

- Lists and other data (`data/`, `reports/`): [CC0 1.0](LICENSE-DATA), public domain dedication.
- Scripts, workflows and documentation: [MIT](LICENSE).

The legal pages in `docs/` are maintained in this repository. Update them when the app's data practices change.
