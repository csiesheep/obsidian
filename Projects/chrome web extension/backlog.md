# Plainbolt extensions backlog

Rules and status values: [[README]]. Scores: Usage ×2, Pay, Evidence, No host perms, Competition gap, Effort (5 = easy); total /35; ≥ 24 to build.
Order = build order. The build task takes the top 2 `ready-to-build` rows.

## Shipped / taken

| Product | Repo | Status |
|---|---|---|
| Plainbolt Tabs | `C:\Users\sheep\code\plainbolt-tabs` | submitted 2026-12-04 |
| Plainbolt Dial (speed dial new tab) | `C:\Users\sheep\code\plainbolt-ext2` | built 2026-12-05, waiting for owner upload |

## Backlog

Seeded 2026-12-07 from `C:\Users\sheep\code\plainbolt-ext2\proposal.md` (evidence gathered 2026-12-04). The research task must re-check each before promoting it. Last reordered 2026-12-08 23:00 run (see [[2026-12-08]]).

| # | Candidate | Main competitor(s) | Score | Evidence date | Status | Slug / repo | Notes |
|---|---|---|---|---|---|---|---|
| 1 | Side-panel notes with version history (Plainbolt Notes) | Sticky Notes 3.8, Note Anywhere | 28 | 2026-12-07 | launch-ready | `notes` → [[notes/設計報告]]; repo `C:\Users\sheep\code\plainbolt-notes`; SHA `ca1c289` | recent avg 3.20 / 3.10; "ALL MY NOTES GOT ERASED" (2026-01-29); no host perms; $15 once |
| 2 | Focus / interval timer (Plainbolt Focus) | Focus To-Do (500k, 4.84), Marinara New (20k, 3.23), Otto (60k, `<all_urls>`) | 26 | 2026-12-08 | launch-ready | `focus` → [[focus/設計報告]]; repo `C:\Users\sheep\code\plainbolt-focus`; SHA `cdff75d` | Marinara (90k) removed 2026-08-31; Marinara New "Paywalled Stats - for shame." (2026-11-11, 1★); Otto $29/yr, $66 lifetime; no host perms, no tabs; $9 once |
| 3 | Website blocker / daily time limits | BlockSite, StayFocusd | 24 | 2026-12-04 | researched | | needs site access → design around `declarativeNetRequest` without host perms; LeechBlock NG is free and strong |
| 4 | Auto refresh | Easy Auto Refresh | 24 | 2026-12-04 | researched | | low pay, strong complaints |
| 5 | JSON viewer | JSON Viewer Pro (300k, 4.45, free), JSONVue (900k, 2023) | 23 | 2026-12-08 | researched | | JSON Formatter (2M, 1.51) removed 2026-12-02; but JSON Viewer Pro is free, ad-free, updated 2026-11-08 → gap 3→2; needs page access; weak brand fit |
| 6 | Read-later after Pocket's shutdown | — | 23 | 2026-12-04 | researched | | |
| 7 | Bookmarks side panel | Bookmark Sidebar | 23 | 2026-12-04 | researched | | |
| 8 | Simple local to-do list (popup / side panel) | Focus To-Do, Todoist, Balance (40k, 2023), New Tab Todo (30k, recent avg 2.60) | 23 | 2026-12-08 | idea | | no 50k+ complaint wave; New Tab Todo "this is not a simple task extension" (2026-09-21, 1★); overlaps Notes (could be a checklist note type) |
| 9 | Website time tracker | Web Activity Time Tracker (sold) | 21 | 2026-12-04 | researched | | |
| 10 | Colour picker (EyeDropper API) | ColorZilla (4M, 4.69), ColorPick Eyedropper (1M, 3.86) | 19 | 2026-12-07 | rejected | | no dated complaint wave; ColorZilla still 4.70 recent avg |
| 11 | Calendar checker | Checker Plus | 19 | 2026-12-04 | rejected | | effort and Google API |
| 12 | Text expander | Magical, Free Auto Text Expander | 19 | 2026-12-04 | rejected | | needs all-sites access |
| 13 | Full-page screenshot | GoFullPage (11M, 4.91), FireShot (3M, 4.94) | 16 | 2026-12-08 | rejected | | GoFullPage pulled 2026-08 but back (v8.12, 2026-11-25); no gap |
| 14 | Form recovery | Typio successor | 15 | 2026-12-04 | rejected | | needs all-sites access, low usage |
| 15 | Save image as type / WebP converter | Save image as Type (100k, 4.97), Save Image As Type (80k, 3.81) | 14 | 2026-12-08 | rejected | | hijacked original removed 2026-03; niche already refilled; low daily use; image fetch needs host access |
