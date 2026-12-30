---
title: Hashwall
home: true
key: home
slug: ""
---

<section class="hero">
  <div class="hero-inner">
    <img class="hero-logo" src="{{ "/assets/images/logo-128.png" | relative_url }}" width="88" height="88" alt="Hashwall app icon">
    <p class="eyebrow">iPhone call blocking · open data</p>
    <h1>Your phone.<br>Your lists.<br>Your rules.</h1>
    <p class="hero-lead">
      Hashwall blocks spam calls with lists you control: your own numbers and ranges, lists you
      choose to follow, and a community list with public rules and a public history. No hidden
      blocking decisions.
    </p>
    <div class="hero-actions">
      <a class="button button-primary" href="https://apps.apple.com/app/hashwall/id6843665457">Get it on the App Store &#8599;</a>
      <a class="button button-ghost" href="#how-it-works">See how it works</a>
      <a class="button button-ghost" href="https://github.com/g4bcloud/hashwall-data">Browse the open data &#8599;</a>
    </div>
    <p class="hero-note">Free on the App Store · optional Hashwall Plus, €1.99 once</p>
  </div>
</section>

<section class="facts" aria-label="At a glance">
  <div class="facts-inner">
    <div class="fact">
      <strong>Allow wins</strong>
      <span>Your Allow list overrides every list you follow.</span>
    </div>
    <div class="fact">
      <strong>Public rules</strong>
      <span>The list, the counting code and every change are in the open.</span>
    </div>
    <div class="fact">
      <strong>On-device</strong>
      <span>iOS applies the list. Hashwall never sees who calls you.</span>
    </div>
    <div class="fact">
      <strong>No subscription</strong>
      <span>Free to download. Hashwall Plus is €1.99 once, after a 30-day trial.</span>
    </div>
  </div>
</section>

<main>
  <section class="section">
    <div class="section-inner section-intro">
      <p class="section-kicker">What it is</p>
      <h2>A call blocker you can audit</h2>
      <p class="section-lead">
        Most blockers ask you to trust a database you can't inspect. Hashwall splits the problem in
        two. The app is closed source and lives on your iPhone. Everything that decides which
        numbers the community list blocks lives in this public repository: the reports in reduced
        form, the counting script, the allow list and the final JSON.
      </p>
      <p class="section-lead">
        That split has a limit: this repository can prove how the community list is built, but it
        can't prove what the closed app does on your phone. What you can audit is the data, the
        rules and every change to them.
      </p>
      <p class="section-lead">
        You can follow that community list, follow lists published by other people, or use only
        your own entries. Lists add blocks. They can never override a number you allowed, and you
        can turn off or remove any list at any time.
      </p>
    </div>
  </section>

  <section class="section section-tinted" id="how-it-works">
    <div class="section-inner">
      <p class="section-kicker">How it works</p>
      <h2>From a spam call to a blocked number</h2>
      <p class="section-note">
        <strong>Just launched:</strong> reporting is live, and the community list is still small.
        Each report from the app opens a public GitHub issue, so you need a GitHub account to send
        one.
        <a href="https://github.com/g4bcloud/hashwall-data#reporting">Technical details</a>.
      </p>
      <ol class="steps">
        <li class="step">
          <span class="step-number">1</span>
          <h3>Someone reports it</h3>
          <p>
            In the app, you'll enter the number that called. Hashwall opens a report in your
            browser for you to review and submit on GitHub, which needs a GitHub account. The app
            holds no GitHub password or token. The report is checked before it counts.
          </p>
        </li>
        <li class="step">
          <span class="step-number">2</span>
          <h3>The public tally counts reporters, you choose the threshold</h3>
          <p>
            A scheduled script counts <strong>different people</strong> reporting each number and
            publishes the counts. In the app, you choose whether your phone blocks a number after
            <strong>one, two or three reports</strong>. Three is the default, and the public allow
            list always wins. Repeating a report from the same person doesn't add weight. Only the
            number, a one-way hash of the reporter's random install id, the day and the chosen reason are
            stored.
          </p>
        </li>
        <li class="step">
          <span class="step-number">3</span>
          <h3>Your iPhone installs the list</h3>
          <p>
            Hashwall downloads the public list and hands it to iOS in small batches, with a
            progress ring and a group estimate. Long updates are more reliable with the app open,
            so keep it in the foreground until it finishes. After that, iOS blocks matching calls
            on the device.
          </p>
        </li>
      </ol>
    </div>
  </section>

  <section class="section">
    <div class="section-inner">
      <p class="section-kicker">What you control</p>
      <h2>Built around your own lists</h2>
      <div class="feature-grid">
        <article class="feature">
          <h3>Block, allow and name</h3>
          <p>
            Add single numbers or wildcard ranges such as <code>+3316212####</code>, where each
            <code>#</code> stands for any digit. Keep your own block list, an allow list that
            always wins, and caller names you trust.
          </p>
        </article>
        <article class="feature">
          <h3>Follow any public list</h3>
          <p>
            Paste a public web address. Plain text, JSON, CSV and list files from the Begone
            call-blocking app all work. Following a list never gives it control over your Allow
            list.
          </p>
        </article>
        <article class="feature">
          <h3>Choose what loads first</h3>
          <p>
            Drag followed lists into priority order. iOS limits how many numbers one load can
            contain, so Hashwall installs entries in batches in your order and tells you when a
            list is only partly active.
          </p>
        </article>
        <article class="feature">
          <h3>Update when you want</h3>
          <p>
            Updates are manual by default, with an optional update-at-startup switch. The app
            shows “Updates available” instead of surprising you with a long rebuild.
          </p>
        </article>
        <article class="feature">
          <h3>See what is active</h3>
          <p>
            Settings shows how many numbers are blocked, how many batches the next update will
            run, and whether the last update finished or was refused.
          </p>
        </article>
        <article class="feature">
          <h3>Report without a token on your phone</h3>
          <p>
            The app hands a report to your browser for you to review and submit. It won't hold a
            GitHub password or token. Reports are public GitHub Issues, so you need a GitHub
            account, and they aren't anonymous there.
          </p>
        </article>
      </div>
    </div>
  </section>

  <section class="section section-tinted">
    <div class="section-inner split">
      <div class="split-copy">
        <p class="section-kicker">Open by design</p>
        <h2>The community list is a file, not a black box</h2>
        <p>
          The app downloads <code>data/blocklist.json</code>. Its history is the history of every
          number that was added or removed. The allow list, the report files and the scripts that
          validate and count them sit next to it.
        </p>
        <p>
          The rules are deliberately simple: three different people reporting a number add it by
          default, an allow-list entry always protects it, and one person counts once per number.
          For your own phone, the app lets you choose one or two reports instead; that catches more
          spam but can block a legitimate number someone reported once. This is not abuse-proof.
          Someone could create fake reporter identities. The threshold limits the damage, and the
          whole process is visible for anyone to challenge.
        </p>
        <p>
          <a class="text-link" href="https://github.com/g4bcloud/hashwall-data/blob/main/data/blocklist.json">See the list file (empty today) &#8599;</a><br>
          <a class="text-link" href="https://github.com/g4bcloud/hashwall-data/blob/main/scripts/tally.py">Read the counting script &#8599;</a><br>
          <a class="text-link" href="https://github.com/g4bcloud/hashwall-data/commits/main/data/blocklist.json">Follow every change &#8599;</a>
        </p>
      </div>
      <div class="code-card" aria-label="Example blocklist entry">
        <div class="code-card-bar">
          <span></span><span></span><span></span>
          <code>blocklist.json</code>
        </div>
        <pre><code>{
  "version": 1,
  "numbers": [
    "+33162000000"
  ],
  "ranges": []
}</code></pre>
        <p class="code-card-note">
          Example only. A number appears in the real file after the public tally adds it. A
          matching allow-list entry keeps it out.
        </p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="section-inner">
      <p class="section-kicker">Lists for your country</p>
      <h2>Follow a list, or publish your own</h2>
      <p class="section-lead">
        The in-app catalog points to lists for France, Switzerland, Spain and Italy, including
        telemarketing ranges and third-party lists from the Begone call-blocking app. Each entry
        names its maintainer and warns when a list can block legitimate callers. Hashwall doesn't
        vouch for third-party lists; read the caution before following one. Your own lists work
        with international numbers from any country.
      </p>
      <div class="list-cards">
        <article class="list-card">
          <h3>Use the catalog</h3>
          <p>
            Open <strong>Community</strong> in the app to browse recommended lists, see their size
            and follow one. You can also paste any list address yourself.
          </p>
          <a class="text-link" href="https://github.com/g4bcloud/hashwall-data/blob/main/data/catalog.json">Browse catalog.json &#8599;</a>
        </article>
        <article class="list-card">
          <h3>Publish a list</h3>
          <p>
            A list is a text, JSON or CSV file at a stable public web address. Use <code>+</code>
            entries, one per line, and <code>#</code> for a wildcard digit. Keep the address
            stable and explain how to report mistakes.
          </p>
          <a class="text-link" href="{{ "/list-format" | relative_url }}">Read the list format</a>
        </article>
      </div>
    </div>
  </section>

  <section class="section section-tinted">
    <div class="section-inner pricing">
      <div>
        <p class="section-kicker">Price</p>
        <h2>Free to download. No subscription.</h2>
        <p>
          Hashwall is <a href="https://apps.apple.com/app/hashwall/id6843665457">free on the App Store</a>. Every new install gets a 30-day
          free trial of the full app. After that, <strong>Hashwall Plus</strong> is an optional
          <strong>€1.99</strong> one-time purchase. Blocking your own numbers and ranges stays free,
          with or without it.
        </p>
        <p>
          The trial and Hashwall Plus cover following, updating and importing lists, and reporting spam.
          When the trial ends without Hashwall Plus, lists you follow stay visible and keep blocking
          with their last downloaded data. Adding, updating and importing lists, and reporting,
          stop until you get Hashwall Plus.
        </p>
      </div>
      <div class="price-card">
        <span class="price-amount">€1.99</span>
        <span class="price-once">Hashwall Plus, one-time purchase</span>
        <ul>
          <li>30-day full trial</li>
          <li>No subscription</li>
          <li>One payment, no renewals</li>
          <li>Your own lists stay free</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="section-inner section-intro">
      <p class="section-kicker">Questions</p>
      <h2>The short answers</h2>
      <details>
        <summary>Does Hashwall see who is calling me?</summary>
        <p>
          No. iOS does the blocking on the device using the lists the app installs. Hashwall
          downloads list files; it does not receive your incoming calls.
        </p>
      </details>
      <details>
        <summary>Can a list I follow block someone I allowed?</summary>
        <p>
          No. Your Allow list is applied on top of every other list. You can also turn a list off
          or remove it, and the app warns you when a list is broad enough to catch legitimate
          callers.
        </p>
      </details>
      <details>
        <summary>Is the app open source?</summary>
        <p>
          No. The app is closed source. The community list, the allow list, the catalog, the report
          pipeline and these pages are open, because those are the parts that decide what the
          community list blocks.
        </p>
      </details>
      <details>
        <summary>What happens with a list larger than iOS accepts?</summary>
        <p>
          Hashwall installs entries in batches, in the order you chose. It learns the size your
          phone accepts and shows how much of each list is active. A list that only partly fits is
          marked in the app rather than failing silently.
        </p>
      </details>
      <details>
        <summary>Can I report a number without making my report public?</summary>
        <p>
          No. Reports go through public GitHub Issues, and your GitHub account is visible on the
          issue. Don't report numbers belonging to people you know, and don't add personal details.
          Stored report data is reduced to the reported number, a one-way hash of a random install
          id and the day. Public reporting is not open yet. See the
          <a href="{{ "/privacy" | relative_url }}">Privacy Policy</a>.
        </p>
      </details>
      <details>
        <summary>What if a number is blocked by mistake?</summary>
        <p>
          For the community list, open a public issue to ask for the number to be protected on the
          allow list. Numbers on that list are never added, however many reports they get. For a
          third-party list, contact its maintainer, or turn the list off in the app.
        </p>
      </details>
    </div>
  </section>

  <section class="section section-final">
    <div class="section-inner final-inner">
      <h2>Read the list before you trust it</h2>
      <p>The data, the rules and the history are all public.</p>
      <div class="hero-actions">
        <a class="button button-primary" href="https://github.com/g4bcloud/hashwall-data">Explore the repository &#8599;</a>
        <a class="button button-secondary" href="{{ "/list-format" | relative_url }}">Publish your own list</a>
      </div>
    </div>
  </section>
</main>