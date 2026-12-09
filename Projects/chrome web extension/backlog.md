# Plainbolt extensions backlog

Rules and status values: [[README]]. Scores: Usage ×2, Pay, Evidence, No host perms, Competition gap, Effort (5 = easy); total /35; ≥ 24 to build.
Order = build order. The build task takes the top 2 `ready-to-build` rows.

## Shipped / taken

| Product | Repo | Status |
|---|---|---|
| Plainbolt Tabs | `C:\Users\sheep\code\plainbolt-tabs` | submitted 2026-12-04 |
| Plainbolt Dial (speed dial new tab) | `C:\Users\sheep\code\plainbolt-ext2` | built 2026-12-05, waiting for owner upload |

## Backlog

Seeded 2026-12-07 from `C:\Users\sheep\code\plainbolt-ext2\proposal.md` (evidence gathered 2026-12-04). The research task must re-check each before promoting it. Last reordered 2026-12-09 23:00 run (see [[2026-12-09]]).

| # | Candidate | Main competitor(s) | Score | Evidence date | Status | Slug / repo | Notes |
|---|---|---|---|---|---|---|---|
| 1 | Side-panel notes with version history (Plainbolt Notes) | Sticky Notes 3.8, Note Anywhere | 28 | 2026-12-07 | emailed | `notes` → [[notes/設計報告]]; repo `C:\Users\sheep\code\plainbolt-notes`; SHA `ca1c289` | recent avg 3.20 / 3.10; "ALL MY NOTES GOT ERASED" (2026-01-29); no host perms; $15 once |
| 2 | Focus / interval timer (Plainbolt Focus) | Focus To-Do (500k, 4.84), Marinara New (20k, 3.23), Otto (60k, `<all_urls>`) | 26 | 2026-12-08 | emailed | `focus` → [[focus/設計報告]]; repo `C:\Users\sheep\code\plainbolt-focus`; SHA `cdff75d` | Marinara (90k) removed 2026-08-31; Marinara New "Paywalled Stats - for shame." (2026-11-11, 1★); Otto $29/yr, $66 lifetime; no host perms, no tabs; $9 once |
| 3 | Auto refresh (Plainbolt Refresh) | Easy Auto Refresh (1M, 3.09, recent 2.70), Auto Refresh Plus (1M, 4.87, subscription), Tab Reloader (100k, 4.53, free) | 25 | 2026-12-09 | ready-to-build | `refresh` → [[refresh/設計報告]] | Easy Auto Refresh 1★ 36%, subscription only ($29.95/yr); "wdym you need to pay to use it on multiple tabs?" (CWS, 2026-06-12); no tabs, no host perms (optional per-site for Pro); $7 once |
| 4 | Website blocker / daily time limits | BlockSite (1M, 4.47, recent 4.30), StayFocusd (700k, 4.38), LeechBlock NG (100k, 4.92, free) | 24 | 2026-12-09 | researched | | big players healthy; AMO BlockSite "They emailed me my password in plaintext." (2026-06-28, 1★); DNR `block` needs no host perms but custom block page and time limits do; Freedom $99.50 lifetime |
| 5 | Tab suspender on native discarding | Auto Tab Discard (200k, 4.17), Tab Suspender (100k, 3.14), Great Suspender Reloaded (40k, 3.93) | 24 | 2026-12-09 | researched | | "it deleted all my tabs that it had made inactive!" (CWS, 2026-09-29); `tabs.discard` keeps real URLs → no tab loss, no host perms; no paid tier anywhere (Pay 1); overlaps Plainbolt Tabs and Chrome Memory Saver |
| 6 | JSON viewer | JSON Viewer Pro (300k, 4.45, free), JSONVue (900k, 2023) | 23 | 2026-12-08 | researched | | JSON Formatter (2M, 1.51) removed 2026-12-02; but JSON Viewer Pro is free, ad-free, updated 2026-11-08 → gap 3→2; needs page access; weak brand fit |
| 7 | Read-later after Pocket's shutdown | — | 23 | 2026-12-04 | researched | | |
| 8 | Bookmarks side panel | Bookmark Sidebar | 23 | 2026-12-04 | researched | | |
| 9 | Clipboard history (context-menu save, no site access) | Clipboard History Pro (100k, 3.93, $5/mo), Permanent Clipboard (40k, 4.49) | 23 | 2026-12-09 | idea | | every competitor has `<all_urls>`; complaints thin: "My clipboard doesn't last long even if I were to pin them." (CWS, 2026-12-01); auto-capture needs offscreen polling, unproven in MV3 |
| 10 | Simple local to-do list (popup / side panel) | Focus To-Do, Todoist, Balance (40k, 2023), New Tab Todo (30k, recent avg 2.60) | 23 | 2026-12-08 | idea | | no 50k+ complaint wave; New Tab Todo "this is not a simple task extension" (2026-09-21, 1★); overlaps Notes (could be a checklist note type) |
| 11 | History archive past 90 days | Better History (100k, 4.86, no reply), Export Chrome History (100k, 4.57, last update 2022) | 21 | 2026-12-09 | researched | | "Only exports the last 3 months" (CWS, 2026-02-16); feature requests, not a complaint wave; `history` permission gives a scary install warning |
| 12 | Website time tracker | Web Activity Time Tracker (sold) | 21 | 2026-12-04 | researched | | |
| 13 | Colour picker (EyeDropper API) | ColorZilla (4M, 4.69), ColorPick Eyedropper (1M, 3.86) | 19 | 2026-12-07 | rejected | | no dated complaint wave; ColorZilla still 4.70 recent avg |
| 14 | Calendar checker | Checker Plus | 19 | 2026-12-04 | rejected | | effort and Google API |
| 15 | Text expander | Magical, Free Auto Text Expander | 19 | 2026-12-04 | rejected | | needs all-sites access |
| 16 | Full-page screenshot | GoFullPage (11M, 4.91), FireShot (3M, 4.94) | 16 | 2026-12-08 | rejected | | GoFullPage pulled 2026-08 but back (v8.12, 2026-11-25); no gap |
| 17 | Form recovery | Typio successor | 15 | 2026-12-04 | rejected | | needs all-sites access, low usage |
| 18 | Save image as type / WebP converter | Save image as Type (100k, 4.97), Save Image As Type (80k, 3.81) | 14 | 2026-12-08 | rejected | | hijacked original removed 2026-03; niche already refilled; low daily use; image fetch needs host access |
| 19 | RSS / feed reader | RSS Feed Reader (500k, 4.06), Feedbro (removed 2026-08-31, 10k on Chrome) | — | 2026-12-09 | rejected | | every reader needs host permissions to fetch feeds; Feedbro was small on Chrome |
| 20 | Download manager | Chrono (800k, 4.54, MV3, updated 2026-09-22) | — | 2026-12-09 | rejected | | healthy leader, positive reviews; `<all_urls>` |
