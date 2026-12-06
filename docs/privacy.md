---
title: Privacy Policy
---

# Privacy Policy

> **Not reviewed by a lawyer.** This page describes what Hashwall does today. It is not legal
> advice. The project's controller identity, legal basis and retention rules still need review
> before the app is published.

_Last updated: 2026-12-06_

## The short version

Hashwall has no account, no analytics and no advertising. Your block, allow and caller-name lists
stay on your iPhone. Hashwall does not read your contacts, call history or messages.

iOS, not Hashwall, blocks calls. Hashwall gives iOS lists of numbers and never sees your incoming
or outgoing calls.

## What stays on your device

- Your block, allow and caller-name entries, including wildcard ranges.
- Copies of lists you follow, settings such as your report threshold, and whether you unlocked
  the app.
- A random reporter ID generated for this install. It is not your Apple ID, phone number or email.
- Reports waiting to be sent.
- The trial start date in the iOS Keychain and Apple's signed first-download date.

The app uses this data to do its job. It does not upload your lists, settings, contacts or call
history.

## What leaves your device

### Downloading lists

The app downloads the community list and its report-count data from jsDelivr, which serves this
project's public repository. It downloads any other list you follow from that list's web address.
As with any web request, the host can see your IP address. Hashwall does not add your name,
Apple ID or reporter ID to these requests.

### Reporting a spam number

Reporting is optional. The app opens a pre-filled GitHub Issue in your browser, and you choose
whether to tap **Submit new issue**. You need a GitHub account to file it.

The Issue body contains:

- the phone number you report,
- a one-way hash of this install's random reporter ID, created on your device, and
- the time of the report.

The Issue is public and is linked to the GitHub account you file it with. Hashwall cannot make it
anonymous to GitHub. It also stays public if the automation closes it.

A GitHub Action validates the report and writes a reduced record to this public repository:
the number, a one-way hash and the **day**, not the time. The original Issue can still contain the
full timestamp. Public report data also includes `report-counts.json`, so a number may appear
publicly with one or more distinct reports even before it reaches the default blocking
threshold. By default, three distinct reports add a number to the community blocklist. The app
lets you lower that threshold to one or two for your own phone.

**Do not report numbers that belong to people you know, and do not include personal details in
the Issue.**

### Purchases

Apple processes the unlock purchase and any refunds. Hashwall does not see your payment details.
The app receives Apple's signed transaction status to unlock the paid features. Apple's handling
of that transaction is covered by Apple's own terms and privacy policy.

## How long data is kept

Local data stays until you delete the app's data or uninstall the app. iOS may keep the Keychain
trial date after a reinstall, which stops a reinstall from restarting the trial.

Public GitHub Issues and the reduced report records have no fixed deletion schedule. They stay
in the repository history until they are removed. Because the reduced records contain only a
hash, the project cannot tell which of them came from your install from the hash alone. The
Issue itself remains visible under your GitHub account, like any other Issue you file.

## Your choices

- Do not follow third-party lists or file reports if you do not want those requests to leave your
  device.
- Uninstalling the app removes its local lists, settings and outbox. iOS may keep the Keychain
  trial date, as described above.
- To ask for a number to be removed from the public list, open a
  [GitHub issue](https://github.com/g4bcloud/hashwall-data/issues). Do not post private details
  in that issue.

## Children

Hashwall is not directed at children. Do not use it to report numbers belonging to children or
other people you know.

## Changes

Changes to this policy will be published on this page with a new date.

## Contact

The project's contact is its public
[GitHub Issues page](https://github.com/g4bcloud/hashwall-data/issues). Do not post personal
information there. The project does not currently publish a private contact address.
