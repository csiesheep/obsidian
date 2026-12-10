# Plainbolt extensions backlog

Rules and status values: [[README]]. Scores: Usage ×2, Pay, Evidence, No host perms, Competition gap, Effort (5 = easy); total /35; ≥ 24 to build.
Order = build order. The build task takes the top 2 `ready-to-build` rows.

## Shipped / taken

| Product | Repo | Status |
|---|---|---|
| Plainbolt Tabs | `C:\Users\sheep\code\plainbolt-tabs` | submitted 2026-12-04 |
| Plainbolt Dial (speed dial new tab) | `C:\Users\sheep\code\plainbolt-ext2` | built 2026-12-05, waiting for owner upload |

## Backlog

Seeded 2026-12-07 from `C:\Users\sheep\code\plainbolt-ext2\proposal.md` (evidence gathered 2026-12-04). The research task must re-check each before promoting it. Last reordered 2026-12-10 23:00 run (see [[2026-12-10]]).

| # | Candidate | Main competitor(s) | Score | Evidence date | Status | Slug / repo | Notes |
|---|---|---|---|---|---|---|---|
| 1 | Side-panel notes with version history (Plainbolt Notes) | Sticky Notes 3.8, Note Anywhere | 28 | 2026-12-07 | emailed | `notes` → [[notes/設計報告]]; repo `C:\Users\sheep\code\plainbolt-notes`; SHA `ca1c289` | recent avg 3.20 / 3.10; "ALL MY NOTES GOT ERASED" (2026-01-29); no host perms; $15 once |
| 2 | Focus / interval timer (Plainbolt Focus) | Focus To-Do (500k, 4.84), Marinara New (20k, 3.23), Otto (60k, `<all_urls>`) | 26 | 2026-12-08 | emailed | `focus` → [[focus/設計報告]]; repo `C:\Users\sheep\code\plainbolt-focus`; SHA `cdff75d` | Marinara (90k) removed 2026-08-31; Marinara New "Paywalled Stats - for shame." (2026-11-11, 1★); Otto $29/yr, $66 lifetime; no host perms, no tabs; $9 once |
| 3 | Auto refresh (Plainbolt Refresh) | Easy Auto Refresh (1M, 3.09, recent 2.70), Auto Refresh Plus (1M, 4.87, subscription), Tab Reloader (100k, 4.53, free) | 25 | 2026-12-09 | ready-to-build | `refresh` → [[refresh/設計報告]] | Easy Auto Refresh 1★ 36%, subscription only ($29.95/yr); "wdym you need to pay to use it on multiple tabs?" (CWS, 2026-06-12); no tabs, no host perms (optional per-site for Pro); $7 once |
| 4 | Local screen / tab recorder (Plainbolt Record) | Loom (8M, 2.67), Screencastify/Castify (9M, 3.47), Screen Recorder by Erich Behrens (2M, 3.76, last update 2024-06), Screenity (300k, 3.63) | 26 | 2026-12-10 | ready-to-build | `record` → [[record/設計報告]] | free tiers cap videos + watermark (Castify 10 videos/30 min; Loom 25 videos/5 min); "Total rug pull for a long time customer" (CWS, 2026-09-16); "brutal. atlassian has ruined loom" (CWS, 2026-11-25); tabCapture + offscreen, no host perms; $19 once |
| 5 | Website blocker / daily time limits | BlockSite (1M, 4.47, recent 4.60), StayFocusd (700k, 4.38, recent 4.50), LeechBlock NG (100k, 4.92, free), Freedom (50k, 3.23) | 24 | 2026-12-10 | researched |  | still no complaint wave (BlockSite recent avg up 4.30→4.60); pay proven: Freedom $99.50 lifetime, Cold Turkey Pro one-time; design: DNR `block` + optional per-site host perm (gives custom block page and tab URL for that site only, no `tabs`) |
| 6 | Tab suspender on native discarding | Auto Tab Discard (200k, 4.17), Tab Suspender (100k, 3.14), Great Suspender Reloaded (40k, 3.93) | 23 | 2026-12-10 | researched |  | 24→23: paid suspenders all <5k users (Tab Suspender Pro 4k); Chrome Memory Saver already has site exclusions + pinned/audio exemptions, only a fixed timer is missing; "works nowhere near original extension." (CWS, 2026-11-13) |
| 7 | JSON viewer | JSON Viewer Pro (300k, 4.45, free), JSONVue (900k, 2023) | 23 | 2026-12-08 | researched |  | JSON Formatter (2M, 1.51) removed 2026-12-02; but JSON Viewer Pro is free, ad-free, updated 2026-11-08 → gap 3→2; needs page access; weak brand fit |
| 8 | Read-later after Pocket's shutdown | — | 23 | 2026-12-04 | researched |  |  |
| 9 | Bookmarks side panel | Bookmark Sidebar | 23 | 2026-12-04 | researched |  |  |
| 10 | Clipboard history (context-menu save, no site access) | Clipboard History Pro (100k, 3.93, $5/mo), Permanent Clipboard (40k, 4.49) | 23 | 2026-12-09 | idea |  | every competitor has `<all_urls>`; complaints thin: "My clipboard doesn't last long even if I were to pin them." (CWS, 2026-12-01); auto-capture needs offscreen polling, unproven in MV3 |
| 11 | Simple local to-do list (popup / side panel) | Focus To-Do, Todoist, Balance (40k, 2023), New Tab Todo (30k, recent avg 2.60) | 23 | 2026-12-08 | idea |  | no 50k+ complaint wave; New Tab Todo "this is not a simple task extension" (2026-09-21, 1★); overlaps Notes (could be a checklist note type) |
| 12 | HTTP header editor (after ModHeader removal) | ModHeader (900k, removed 2026-07-09 for malware), Requestly (300k, 4.71, `<all_urls>`, 5 free rules), simple-modify-headers (40k, 2024) | 22 | 2026-12-10 | researched |  | "Used to be a nice tool, now it opens AI slop / adds tabs. Garbage" (chrome-stats, 2026-07-08); developer-only audience; header edits need per-site host perm (optional, on rule create) |
| 13 | History archive past 90 days | Better History (100k, 4.86, no reply), Export Chrome History (100k, 4.57, last update 2022) | 21 | 2026-12-09 | researched |  | "Only exports the last 3 months" (CWS, 2026-02-16); feature requests, not a complaint wave; `history` permission gives a scary install warning |
| 14 | Website time tracker | Web Activity Time Tracker (sold) | 21 | 2026-12-04 | researched |  |  |
| 15 | Unlock right-click / copy on click (activeTab only) | Enable right click - allow copy & select (400k, 3.72), Enable Right Click for Google Chrome™ (500k, 3.19, activeTab only, 2023) | 19 | 2026-12-10 | idea |  | one 2-day wave: "Started opening ads without my consent" (CWS, 2026-12-01); clean activeTab competitor exists; hard to charge |
| 16 | Colour picker (EyeDropper API) | ColorZilla (4M, 4.69), ColorPick Eyedropper (1M, 3.86) | 19 | 2026-12-07 | rejected |  | no dated complaint wave; ColorZilla still 4.70 recent avg |
| 17 | Calendar checker | Checker Plus | 19 | 2026-12-04 | rejected |  | effort and Google API |
| 18 | Text expander | Magical, Free Auto Text Expander | 19 | 2026-12-04 | rejected |  | needs all-sites access |
| 19 | Full-page screenshot | GoFullPage (11M, 4.91), FireShot (3M, 4.94) | 16 | 2026-12-08 | rejected |  | GoFullPage pulled 2026-08 but back (v8.12, 2026-11-25); no gap |
| 20 | Form recovery | Typio successor | 15 | 2026-12-04 | rejected |  | needs all-sites access, low usage |
| 21 | Save image as type / WebP converter | Save image as Type (100k, 4.97), Save Image As Type (80k, 3.81) | 14 | 2026-12-08 | rejected |  | hijacked original removed 2026-03; niche already refilled; low daily use; image fetch needs host access; 2026-12-10: original (1M+) sold Nov 2025, removed for affiliate fraud Mar 2026 — still rejected (low daily use, host access) |
| 22 | RSS / feed reader | RSS Feed Reader (500k, 4.06), Feedbro (removed 2026-08-31, 10k on Chrome) | — | 2026-12-09 | rejected |  | every reader needs host permissions to fetch feeds; Feedbro was small on Chrome |
| 23 | Download manager | Chrono (800k, 4.54, MV3, updated 2026-09-22) | — | 2026-12-09 | rejected |  | healthy leader, positive reviews; `<all_urls>` |
