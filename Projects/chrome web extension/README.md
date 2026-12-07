# Plainbolt Chrome extensions: operating manual

Owner decision, 2026-12-07: "let's create daily scheduled task to investigate next chrome web extensions for implementation. you have the whole responsibility of it. keep a daily note into obsidian/projects/chrome web extension/daily analysis/; keep a backlog of planned extensions. then another scheduled task to build 2 new ones based on your investigation and from the backlog; send me the email once the 2 new ones are ready to launch (including all information for the launch)".

Claude owns the choice of what to build, the design, the price and the build. The owner only does accounts, payments, uploads and publishing. Claude decides without asking. It writes every decision with its evidence in this folder.

## Who does what

| Task | When (Taiwan) | What |
|---|---|---|
| `cws-ext-research-daily` | every day, 23:00 | Research niches, update `backlog.md`, write `daily analysis/YYYY-MM-DD.md` |
| `cws-ext-build` | every day, 01:30 | Build the current batch of 2 from the backlog; when both are launch-ready, email the owner once |

## Files

- `backlog.md`: every candidate, its score and status. This is the single list, and both tasks edit it.
  - The research task keeps the evidence and order up to date.
  - The build task changes only the status, repo and SHA of the items it builds.
- `daily analysis/YYYY-MM-DD.md`: one note per day, from the research task. The build task adds a 「建置進度」 section to the same day's note.
- `<slug>/設計報告.md`: one per item once it is `ready-to-build`. It holds the full brief: evidence, competitors, the verb, Free/Pro, price, permissions with reasons, risks.
- `launch/batch-N.md`: the launch pack that was emailed (copy of the email).

## Hard rules (both tasks)

1. **Evidence first.** No candidate without a repeated, recent, fixable complaint on a real listing with users. Quote short phrases verbatim with source and date. Write down how each number was gathered:
   - chrome-stats.com for users, ratings, star mix and permissions;
   - the AMO ratings API for dated low-star reviews: `https://addons.mozilla.org/api/v5/ratings/rating/?addon=<slug>&score=1,2`;
   - the CWS listing and its `/reviews` page;
   - Reddit and the chromium-extensions group.
   Never invent numbers or quotes. If a source can't be opened, say so.
2. **Scoring**, the same as `C:\Users\sheep\code\plainbolt-ext2\proposal.md`:
   - Columns: Usage ×2, Pay, Evidence, No host permissions, Competition gap, Effort (5 = easy). Each 1–5, total out of 35.
   - Usage is weighted double because daily use is what earns more publisher slots.
   - Only items scoring **≥ 24** can be `ready-to-build`.
3. **Permissions:** the narrowest set possible.
   - Strongly prefer no host permissions and no content scripts.
   - If a product needs site access, use `activeTab` or optional host permissions requested on a click, and score "No host perms" low.
   - Every permission gets one sentence of reason in the spec and the listing.
4. **Chrome Web Store policy:**
   - one single purpose;
   - no remote code;
   - no search-engine change unless it goes through the Settings Overrides API;
   - honest listing text (every claim traces to code; no "unlimited" unless it is literally unlimited);
   - privacy policy section ready.
   Check the current program policies at https://developer.chrome.com/docs/webstore/program-policies and record what you checked.
5. **Brand:** publisher Plainbolt.
   - Promise: "your data does not disappear". Local first, versioned backups, no ads, no account, no analytics.
   - Support email csiesheep.games@gmail.com. Site https://plainbolt.pages.dev/.
   - **Nothing related to the owner's games, 小羊遊戲間, or the ghost-story brand 鬼唱詩.**
   - No real people's or companies' brands in names or art. Never clone a competitor's name or look.
6. **Payments:** reuse ExtensionPay.
   - Vendored module and license texts are in `C:\Users\sheep\code\plainbolt-ext2\src\vendor\`; copy them.
   - Extension ID `plainbolt-<slug>`. One-time lifetime plan; the price comes from the evidence.
   - Free must be genuinely useful. Never paywall the thing users are angry about.
7. **Never:** create accounts, register ExtensionPay IDs, upload to or submit in the Chrome Web Store, deploy the site, publish or post anything, buy anything, or type passwords.
   - Those are owner steps. List them in the launch email.
8. **Read-only folders:**
   - `C:\Users\sheep\code\plainbolt-tabs` belongs to another session: never edit, commit or switch branches there.
   - `C:\Users\sheep\code\plainbolt-ext2` (Plainbolt Dial) is also read-only. Copy from both, never write.
9. **Publisher slots:**
   - A Chrome Web Store account gets 2 published extensions by default (CWS blog 2026-08-20, https://developer.chrome.com/blog/cws-review-updates-2026). Plainbolt Tabs and Plainbolt Dial use both.
   - So the launch email must tell the owner to request a limit increase first: Developer Dashboard → the publisher limit request. It is usually answered at once; it may be refused for tenure or usage.
   - Include what to do if it is refused (launch one at a time when a slot frees, or wait).
   - This is also why the Usage score is weighted double.
10. **Owner-facing text** (daily notes, design reports, email) is in Traditional Chinese. Product names, code and store text stay in English.

## Backlog status values

`idea` → `researched` (evidence checked, scored) → `ready-to-build` (`<slug>/設計報告.md` written, score ≥ 24) → `building` (repo exists) → `launch-ready` (all of the bar below met at a SHA) → `emailed` → `launched` (owner says so) · or `rejected` (with the reason).

## Build bar ("launch-ready")

Each product lives in its own local git repo, `C:\Users\sheep\code\plainbolt-<slug>` (no remote). It follows the structure of `plainbolt-ext2`:

1. `docs/spec.md` first. It holds the verb, the Free/Pro boundary, the data model, write → read back → verify → then prune for any stored data, the permission table with reasons, the CWS policy check, and "not in v1".
2. `tests/acceptance.mjs` with **hand-written expected values**, run by `node tests/run.mjs`.
   - Show it red (todo/fail) before product code, then green.
   - Falsify: break one thing per guard, watch it go red, revert. Record this in `docs/verification.md`.
3. Real Chrome check.
   - Copy `tools/chrome-check.mjs` and `tools/cdp.mjs` from ext2. Branded Chrome ignores `--load-extension`, so load the extension via CDP `Extensions.loadUnpacked` in a throwaway headless profile.
   - Run it on the working tree **and** on the unzipped store zip.
   - Look at the screenshots yourself.
4. `node tools/pack.mjs <SHA>` → `dist/plainbolt-<slug>-<ver>-<sha>.zip` built from git objects.
5. Store pack:
   - `store/listing.md` with name, summary ≤ 132 characters, description, single purpose, permission justifications, remote code: none, data-use table, privacy-tab answers;
   - `assets/store/` with 1280×800 screenshots and a 440×280 promo tile, looked at by eye;
   - a 128 px icon.
6. Site pack:
   - `site/<slug>/index.html` product page;
   - `site/privacy-<slug>.html`, a section to paste into the shared privacy policy.
   - Deploying them is an owner/orchestrator step, because the site lives in plainbolt-tabs.
7. `docs/owner-steps.md`: the ExtensionPay registration (exact ID, plan, price), the CWS fields, and the site steps.
8. **Independent check:** dispatch the `orch-checker` agent at the exact SHA (tests, falsify spot-checks, pack). Only its green verdict makes the item `launch-ready`.

## Launch email (sent once per batch, to csiegoat@gmail.com)

The build task sends one Gmail message when **both** products of the batch are `launch-ready`. Subject: `Plainbolt：2 個新擴充功能可以上架了（<name A>、<name B>）`. For each product, the email includes:
- name and one-line pitch;
- why it was picked, with 3 evidence lines;
- price;
- the repo path, SHA and zip path;
- the ExtensionPay ID and plan;
- every CWS field (or the path to `store/listing.md`);
- the image paths;
- the privacy and site steps;
- the test numbers (harness pass/fail, chrome-check, orch-checker verdict);
- what was not verified.

It also covers, at the top, the publisher-slot step (rule 9). Copy the email to `launch/batch-N.md`, then set both items to `emailed`.
