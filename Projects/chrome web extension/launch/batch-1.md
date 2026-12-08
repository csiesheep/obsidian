# Launch batch 1 (emailed 2026-12-08)

To: owner (csiegoat@gmail.com) · Subject: Plainbolt：2 個新擴充功能可以上架了（Plainbolt Notes、Plainbolt Focus）

```text
owner 你好，

第一批 2 個新擴充功能都建好、驗完了，可以上架：Plainbolt Notes（側邊欄筆記＋版本歷史，$15）與 Plainbolt Focus（專注計時器＋永久紀錄，$9）。下面是上架需要的全部資料。商店文字全部是英文，可以直接貼。

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
第 0 步（先做）：申請發佈名額
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
- 帳號預設只能發佈 2 個擴充功能，Plainbolt Tabs 和 Plainbolt Dial 已經用掉（CWS blog 2026-08-20）。
- 上傳之前，先到 Chrome Web Store Developer Dashboard → 帳號設定裡的 publisher limit（發佈上限）申請提高。理由可以寫：Plainbolt publishes small local-first productivity extensions; two new ones (Plainbolt Notes and Plainbolt Focus) are ready.
- 通常馬上核准。如果被拒（帳號資歷或使用量不夠）：先等 Tabs 或 Dial 累積使用者後再申請；或有名額空出來時一次只上一個，Notes 先（研究分數 28 比 26）。

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
每個產品的順序
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. ExtensionPay：用現有的 Plainbolt 帳號註冊擴充功能 ID、加一個一次性方案（下面有 ID 與價格）。
2. 網站：產品頁＋隱私權政策段落部署到 plainbolt.pages.dev（商店會檢查隱私權網址，要先上線）。
3. CWS：New item → 上傳 zip → 貼商店欄位、圖片、隱私分頁 → Distribution 選 free、所有地區 → 送審。
4. 核准後：在自己的 Chrome 從商店裝一次，照「沒有驗證到的」各試一下；把商店網址告訴我，我放到產品頁與首頁。

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
【A】Plainbolt Notes
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
一句話：Chrome 側邊欄的筆記本，每一次修改都在本機留一個版本，一鍵還原；不用帳號、不碰任何網頁。

為什麼選它（證據）：
- Sticky Notes 3.8（10 萬人）近期平均 3.20、Note Anywhere（10 萬人，全站權限）近期 3.10（chrome-stats，2026-12-07）。
- "ALL MY NOTES GOT ERASED - YEARS OF IMPORTANT NOTES"（Sticky Notes 3.8，2026-01-29，1★）；"First thing it asked was to make an account"（2025-08-24）。
- 側邊欄筆記這一類幾乎是空的：最大的只有 677 人；沒有任何一個有「每次修改都留版本」。研究分數 28/35。

價格：USD 15 一次（Pro）。免費版：筆記數量不限、搜尋、Markdown 預覽、垃圾桶 30 天、右鍵剪貼、匯入匯出、每則保留最近 20 個版本、1 個筆記本。Pro：每則筆記 90 天內所有版本（每則最多 500）、最多 200 個筆記本。

檔案：
- repo：C:\Users\sheep\code\plainbolt-notes
- 上架 SHA：ca1c289（完整 ca1c289f02ceb6d58e3c0e572e0973e500275eab）
- zip（上傳這個）：C:\Users\sheep\code\plainbolt-notes\dist\plainbolt-notes-0.1.0-ca1c289.zip

ExtensionPay：
- 擴充功能 ID：plainbolt-notes（必須完全一樣，程式寫死 ExtPay('plainbolt-notes')）
- 方案：一次性付款 USD 15，nickname `lifetime`，不開試用

CWS 商店欄位（直接貼上；原檔 C:\Users\sheep\code\plainbolt-notes\store\listing.md）：

[Name] Plainbolt Notes
[Summary] Notes in Chrome's side panel. Every edit is kept as a version on your computer, so you can restore any of them. No account.  （123 字元，上限 132）
[Category] Productivity.
[Homepage URL] https://plainbolt.pages.dev/notes/
[Support URL / email] csiesheep.games@gmail.com
[Privacy policy URL] https://plainbolt.pages.dev/privacy.html#notes

[Detailed description]
Plainbolt Notes is a notepad in Chrome's side panel, next to whatever page you are reading. It is built for one promise: your notes do not disappear.

If a notes extension ever lost years of your writing, asked you to make an account before you could type, or wanted to read every site you visit, this one is the opposite. Your notes stay on your computer, every edit is kept as a version, and there is no account and no access to the pages you visit.

WHAT IT DOES

- Opens in Chrome's side panel from the toolbar button or a keyboard shortcut (Ctrl+Shift+Y unless another extension already uses it), so you can write while you read.
- Saves as you type. Each stretch of editing (up to 10 minutes in one window) becomes one version; a big deletion always starts a new version, so the text you deleted stays in History.
- History lists every kept version of a note with its time and length. Preview any of them and restore it in one click. Restoring adds a new version, so a restore can be undone too.
- Keeps a way back: the version just before your most recent restore or import is always kept.
- Checks its own work: each new version is read back and verified before any older version is deleted. If a save fails, your text stays in the editor and the panel says "Not saved".
- Two windows on one note: neither overwrites the other. Both versions are kept in History.
- Search across all your notes.
- Markdown preview: headings, bold, italics, lists, task boxes, quotes, code and links.
- Right-click any selected text and choose "Add selection to Plainbolt Notes" to add it, with the page's title and address, to the note you last opened.
- Trash: deleted notes stay there for 30 days, and you can restore them.
- Light, dark or system theme.

TAKE THEM ANYWHERE

Export all your notes to one .json file, or one note as .md or .txt. Import .json, .md or .txt files. Imports only add notes; nothing you already have is changed.

FREE, AND STAYING FREE

There is no limit on the number of notes. Saving, search, Markdown preview, Trash, the right-click clip, import and export are free. The free version keeps the latest 20 versions of each note, plus the version before your most recent restore or import. Free has one notebook.

PLAINBOLT NOTES PRO

Pro keeps every version of every note for 90 days (up to 500 versions per note), so you can go back to how a note looked last week or last month. Pro also adds notebooks: up to 200 notebooks to sort your notes.

Pro is $15 once. You sign in with an email address; there is no Google account link. If Pro ends, the versions saved while you had it are still kept for their 90 days, and notebooks you made stay.

PRIVATE BY DESIGN

- Your notes and their history are stored only on your computer, in Chrome's local extension storage. They are never uploaded and never synced.
- No access to the pages you visit. The extension reads a page's title only when you click "Add selection to Plainbolt Notes" on it; the selected text comes from Chrome's right-click menu.
- No analytics, no telemetry, no ads.
- The only network connection the extension makes is for Pro: it asks the payment service ExtensionPay whether your license is active, and only after you first open the Pro payment or sign-in page.

Full policy: https://plainbolt.pages.dev/privacy.html#notes

ONE THING TO KNOW

Your notes live only in this Chrome profile on this computer. Use "Export all notes" now and then to keep a copy somewhere else.

SUPPORT

Questions, bugs or a refund: write to csiesheep.games@gmail.com. A real person replies within 2 business days.

隱私分頁（Privacy practices）：

[Single purpose]
Plainbolt Notes has one purpose: to let the user write notes in Chrome's side panel and keep a restorable history of every edit, on their own computer.

[Permission justifications]
The extension requests exactly these six permissions, no optional permissions, and no host permissions. They match `manifest.json` (`"permissions": ["sidePanel", "storage", "unlimitedStorage", "alarms", "contextMenus", "activeTab"]`).

· sidePanel：Needed to show the notes in Chrome's side panel, next to the page the user is reading. The toolbar button opens the panel.

· storage：Needed to save the user's notes, their version history, notebooks, the theme setting, the note last opened and the Pro license status. Everything is written to chrome.storage.local, on the user's computer.

· unlimitedStorage：Needed because every edit is kept as a full copy of the note, and Pro keeps up to 500 versions per note. A user with long notes can pass the default quota of chrome.storage.local, and a failed write is exactly how notes get lost.

· alarms：Needed for maintenance about every 6 hours (removing versions past their keep period and notes that have been in Trash for 30 days) and to re-check the Pro license. The extension runs as a service worker that Chrome unloads when idle, so a plain timer cannot do this.

· contextMenus：Needed for the right-click item "Add selection to Plainbolt Notes", shown only when text is selected. Chrome hands the selected text to the extension with the click, so no page is read.

· activeTab：Needed only when the user clicks "Add selection to Plainbolt Notes": it lets the extension read that tab's title, which is added after the selected text. It grants nothing on any other tab or at any other time.

[Remote code] No. None. The extension loads no remotely hosted code.

[Data usage]
| Data | Handled? | Where it goes |
|---|---|---|
| The notes the user writes and their version history | Yes, it is the product | Stays in `chrome.storage.local` on the user's computer. Not transmitted, not synced. |
| Selected text, the page title and the page address | Only when the user clicks "Add selection to Plainbolt Notes" | Added to a note and stored like any other note text. Not transmitted. |
| Email address (Pro only) | Yes, when the user buys or signs in to Pro | Collected and processed by ExtensionPay and Stripe. Stored on the user's computer in the license record (`chrome.storage.local`, not synced) and in ExtensionPay's account record in `chrome.storage.sync`, which Chrome may sync to the user's Google account. |
| License status (Pro only) | Yes | Asked from ExtensionPay with an account key, once one exists: on install or update, when Chrome starts, when the Settings view shows the license box, and about every 6 hours. No note text is sent. |
| Payment information | Not by the extension | Entered on Stripe's page via ExtensionPay. |
| Browsing history, personal communications, location, health, authentication information | No | |
| Analytics, telemetry, advertising identifiers | No | |

Suggested answers for the dashboard's privacy tab:

- Personally identifiable information: tick it (the Pro sign-in email handled by ExtensionPay).
- Financial and payment information: tick it (Pro payments through Stripe via ExtensionPay).
- Website content: tick it (the text the user selects and chooses to add to a note, with that page's title and address; kept on the user's computer only).
- Web history: leave unticked. The extension does not read browsing history; a page address is stored only inside a note the user clipped into.
- All other data types: leave unticked.

Certifications to tick: no selling or transfer outside the approved use cases; no use unrelated to the single purpose; no use for creditworthiness or lending.

圖片：
- 截圖 1280×800：C:\Users\sheep\code\plainbolt-notes\assets\store\screenshot-1.png ～ screenshot-4.png
- 小型宣傳圖 440×280：C:\Users\sheep\code\plainbolt-notes\assets\store\promo-small.png
- 圖示 128：C:\Users\sheep\code\plainbolt-notes\assets\icons\icon128.png（zip 裡已有）

網站與隱私權政策（site 在 plainbolt-tabs repo，要在送審前部署，因為商店會檢查隱私權網址）：
- 產品頁：把 C:\Users\sheep\code\plainbolt-notes\site\notes\index.html 放到 https://plainbolt.pages.dev/notes/
- 圖片放到 /assets/notes/：assets\icons\icon128.png、assets\store\screenshot-1.png、-2、-3
- privacy.html：把 site\privacy-notes.html 那段貼在 "All Plainbolt products" 之前，並在 "Products covered" 那行與頁尾加上 Plainbolt Notes
- 品牌首頁 site/index.html 加一張 Notes 卡片；部署
- 完整步驟：C:\Users\sheep\code\plainbolt-notes\docs\owner-steps.md

測試數字：
- 驗收 harness：pass 54 / fail 0 / todo 0（寫產品碼前 2/0/12）。120 天模擬：1,449 次修改全部留版本、122 次沒改不寫、保留集合 538 版與規格表獨立計算完全一致。
- 證偽：18 個程式缺陷＋6 個對外文字缺陷，每一個都讓 harness 變紅。
- 真 Chrome（headless、拋棄式 profile）：工作樹 17 ok / 0 fail，解開的 zip 17 ok / 0 fail。
- orch-checker 獨立檢查：ca1c289 green（一般 clone、54/0/0、兩個證偽都紅、zip 19 個檔、zip 的 Chrome 檢查 17/0）。第一次在 761e005 發現 CRLF 環境下一個文字測試會誤紅，已修、重驗。

沒有驗證到的：
- 側邊欄外框、工具列按鈕、Ctrl+Shift+Y 快捷鍵：headless Chrome 不畫瀏覽器 UI；面板頁本身、面板行為、面板路徑都驗過。裝好後請手動按一次工具列按鈕。
- 右鍵選單：選單是瀏覽器 UI，點擊處理用假 chrome 測過（附加到最後打開的筆記、打開那個視窗的側邊欄）。裝好後請在任一網頁選字 → 右鍵 → "Add selection to Plainbolt Notes" 試一次。
- 兩個真視窗同時編輯同一則：引擎層有測試（兩版都留），提示橫幅沒在真 Chrome 跑過。
- ExtensionPay 付款／登入頁：要先註冊 plainbolt-notes。
- 真的磁碟空間滿：用會丟錯的假 storage 測過。

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
【B】Plainbolt Focus
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
一句話：工具列上的專注／休息計時器，每一段專注都記在本機、永遠保留，統計永遠免費；不要帳號、不讀分頁和歷史。

為什麼選它（證據）：
- Marinara（9 萬人、4.77）2026-08-31 被移出商店；接班的 Marinara New（2 萬人）只有 3.23 分（chrome-stats，2026-12-08）。
- "Paywalled Stats - for shame."（Marinara New，2026-11-11，1★）；"Glitchy and incorrect, when you pause and then resume the timer it counts it as a completed pomodoro."（Marinara 2025，2025-10-20，1★）。
- 前五名裡 Otto（6 萬人，$29/年、$66 終身）與 Pomodoro Timer PRO 要全站權限，另外兩個改搜尋或覆寫新分頁。研究分數 26/35。

價格：USD 9 一次（Pro）。免費版：計時、暫停／繼續／跳過、通知與 3 種提示音、每段紀錄永久保留（不限筆數）、所有統計（含每個標籤的統計）、CSV／JSON 匯出與匯入、每日快照保留 7 份、1 個標籤。Pro：最多 100 個標籤、每日目標（1–24 段）與連續天數。

檔案：
- repo：C:\Users\sheep\code\plainbolt-focus
- 上架 SHA：cdff75d（完整 cdff75d3b0cf5ee14e9ff888aaf858bbc1ea8cba）
- zip（上傳這個）：C:\Users\sheep\code\plainbolt-focus\dist\plainbolt-focus-0.1.0-cdff75d.zip

ExtensionPay：
- 擴充功能 ID：plainbolt-focus（必須完全一樣，程式寫死 ExtPay('plainbolt-focus')）
- 方案：一次性付款 USD 9，nickname `lifetime`，不開試用

CWS 商店欄位（直接貼上；原檔 C:\Users\sheep\code\plainbolt-focus\store\listing.md）：

[Name] Plainbolt Focus
[Summary] A focus and break timer in your toolbar. Keeps every session on your computer. Stats are free. No account, no ads.  （114 字元，上限 132）
[Category] Productivity.
[Homepage URL] https://plainbolt.pages.dev/focus/
[Support URL / email] csiesheep.games@gmail.com
[Privacy policy URL] https://plainbolt.pages.dev/privacy.html#focus

[Detailed description]
Plainbolt Focus is a work-and-break interval timer that lives in your toolbar. Click Start, focus, take a break. Every focus session is written down on your computer, and your stats are free.

It is built for one promise: your data does not disappear. It keeps every session, never moves your stats behind a paywall, and never reads your tabs or your browsing history.

THE TIMER

- Focus, short break and long break, with a 25-minute focus, a 5-minute short break and a 15-minute long break to start. Each phase can be 1 to 180 minutes.
- A long break after every 4 focus sessions, or after 2 to 12 if you prefer.
- Start, pause, resume, skip and stop from the toolbar popup. The toolbar icon shows the minutes left.
- A pause really pauses: a session only counts as completed when your focused time reaches the full length. Pausing and resuming never finishes it early.
- If Chrome restarts or the timer's background process is unloaded, the time left is worked out again from when you started and how long you paused, so it stays right.
- When a phase ends: a desktop notification, with a button to start the next phase, and one of three built-in sounds: chime, bell or wood block. Both can be turned off. The next phase can also start on its own.

EVERY SESSION, KEPT

- Plainbolt Focus keeps every session: when it started and ended, how long you focused, and its tag. There is no limit on how many.
- Stop early and the session is still kept, marked as stopped early.
- Each new session is read back and checked after it is saved, before your stats are updated. If something goes wrong, the session is kept aside and saved again later.
- Once a day, the first time you open it, it saves a full snapshot of your sessions, tags and settings, and keeps the latest 7 snapshots. Restore one in one click; restoring first saves a snapshot of what you have now, so it can be undone. (Chrome gives an extension about 10 MB, so once a log grows very large, fewer snapshots fit; your sessions always come first.)

FREE STATS

- Today, this week, this month and all time: time focused, sessions completed, sessions stopped early, and days with focus.
- A bar chart per day (per month for all time), and totals for each tag.
- Export everything as CSV or JSON at any time. Import a JSON export to bring sessions back; import only adds, it never deletes.

FREE

The timer, notifications, sounds, every session kept, all stats, export and import, daily snapshots, and 1 tag.

PLAINBOLT FOCUS PRO

Pro is $9 once and adds:
- Tags for your projects: up to 100 tags, each with its own totals.
- A daily goal of 1 to 24 focus sessions, and your streak of days that met it.

Tags made while you have Pro stay after it ends: you can still pick them, see their stats and export them; only adding new ones needs Pro.

Pro is sold by Plainbolt (not Google) through ExtensionPay, with payment by Stripe. You sign in with an email address; there is no Google account link. For a refund, write to the support address below.

PRIVATE BY DESIGN

- Your sessions, tags and settings are stored only on your computer, in Chrome's local extension storage. They are never uploaded and never synced.
- No access to any website. The extension cannot read your tabs, the pages you visit or your browsing history.
- No analytics, no telemetry, no ads.
- The only network connection the extension makes is for Pro: it asks the payment service ExtensionPay whether your license is active, and only after you first open the Pro payment or sign-in page.

Full policy: https://plainbolt.pages.dev/privacy.html#focus

A TIP

Export a copy now and then. Uninstalling erases an extension's local data, snapshots included, and users have reported that Chrome's "Repair extension" can too.

SUPPORT

Questions, bugs or a refund: write to csiesheep.games@gmail.com. A real person replies within 2 business days.

隱私分頁（Privacy practices）：

[Single purpose]
Plainbolt Focus has one purpose: a work/break interval timer in the toolbar that keeps a local, versioned log of every focus session, with statistics about those sessions.

[Permission justifications]
The extension requests exactly these four permissions and no host permissions. They match `manifest.json` (`"permissions": ["alarms", "notifications", "storage", "offscreen"]`).

· alarms：Needed to wake the extension's service worker exactly when a focus or break ends, to update the minutes shown on the toolbar icon once a minute while the timer runs, and to re-check the Pro license about every 6 hours. Chrome unloads the service worker when idle, so a plain timer cannot do this.

· notifications：Needed to show one desktop notification when a focus or break ends, with a button to start the next phase (unless the next phase starts on its own). The user can turn notifications off. There are no other notifications.

· storage：Needed to save the user's settings, the timer's state, their tags, their focus sessions, the daily snapshots and the Pro license status in chrome.storage.local, on the user's computer.

· offscreen：A service worker cannot play sound. When a phase ends and the sound is on, the extension opens an offscreen document with the AUDIO_PLAYBACK reason to play one short built-in sound (generated with Web Audio, no files), then closes it.

[Remote code] No. None. The extension loads no remotely hosted code. The ExtensionPay library is included in the package (`src/vendor/ExtPay.module.js`).

[Data usage]
| Data | Handled? | Where it goes |
|---|---|---|
| Focus sessions (start and end time, focused time, length, completed or stopped early, tag), tag names, settings, daily snapshots | Yes, it is the product | Stays in `chrome.storage.local` on the user's computer. Not transmitted, not synced. |
| Email address (Pro only) | Yes, when the user buys or signs in to Pro | Collected and processed by ExtensionPay and Stripe. Stored on the user's computer in the license record (`chrome.storage.local`, not synced) and in ExtensionPay's account record in `chrome.storage.sync`, which Chrome may sync to the user's Google account. |
| License status (Pro only) | Yes | Asked from ExtensionPay with an account key, once one exists: on install or update, when Chrome starts, when the license box is shown, and about every 6 hours. No session data is sent. |
| Payment information | Not by the extension | Entered on Stripe's page via ExtensionPay. |
| Browsing history, website content, tabs, personal communications, location, health, authentication information | No | |
| Analytics, telemetry, advertising identifiers | No | |

Suggested answers for the dashboard's privacy tab:

- Personally identifiable information: tick it (the Pro sign-in email handled by ExtensionPay).
- Financial and payment information: tick it (Pro payments through Stripe via ExtensionPay).
- Web history, website content, user activity: leave unticked. The extension does not read tabs, pages or history; it records only the timer sessions the user runs.
- All other data types: leave unticked.

Certifications to tick: no selling or transfer outside the approved use cases; no use unrelated to the single purpose; no use for creditworthiness or lending.

圖片：
- 截圖 1280×800：C:\Users\sheep\code\plainbolt-focus\assets\store\screenshot-1.png ～ screenshot-4.png
- 小型宣傳圖 440×280：C:\Users\sheep\code\plainbolt-focus\assets\store\promo-small.png
- 圖示 128：C:\Users\sheep\code\plainbolt-focus\assets\icons\icon128.png（zip 裡已有）

網站與隱私權政策（site 在 plainbolt-tabs repo，要在送審前部署，因為商店會檢查隱私權網址）：
- 產品頁：把 C:\Users\sheep\code\plainbolt-focus\site\focus\index.html 放到 https://plainbolt.pages.dev/focus/（它用到的圖片路徑見 docs\owner-steps.md）
- privacy.html：把 site\privacy-focus.html 那段貼在 "All Plainbolt products" 之前，並在 "Products covered" 那行與頁尾加上 Plainbolt Focus
- 品牌首頁 site/index.html 加一張 Focus 卡片；部署
- 完整步驟：C:\Users\sheep\code\plainbolt-focus\docs\owner-steps.md

測試數字：
- 驗收 harness：pass 103 / fail 0 / todo 0（寫產品碼前 2/0/43）。含「暫停再繼續不會提早完成」、「service worker 被殺後剩餘時間正確」、5 萬筆紀錄的統計。
- 證偽：20 個缺陷，20 個都讓 harness 變紅。
- 真 Chrome：工作樹 22 ok / 0 fail，解開的 zip 22 ok / 0 fail（真的跑 1 分鐘計時、暫停再繼續、鬧鐘結束、寫紀錄、通知一次、offscreen 播音頁開了又關）。
- orch-checker 獨立檢查：cdff75d green（一般 clone、103/0/0、證偽都紅、zip 36 個檔、zip 的 Chrome 檢查 22/0、商店文字與程式 0 不符）。第一次在 def3c01 發現 CRLF 環境下一個文字測試會誤紅，已修、重驗。

沒有驗證到的：
- 聲音沒人聽過、通知沒人看過：headless 只確認有觸發。裝好後請跑一次 1 分鐘的專注。
- 上架版本（packed）在剩不到 30 秒時繼續計時，通知可能晚到最多 30 秒（Chrome 對 packed 擴充功能的鬧鐘最短間隔）；紀錄的時間不受影響。
- 真 Chrome 沒點過：通知上的按鈕、Restore 與 Import 按鈕（都只透過訊息測過）、深色模式、快照空間上限。
- ExtensionPay 付款／登入頁：要先註冊 plainbolt-focus。
- 設計決定（寫在 spec）：沒有 unlimitedStorage，所以快照總量上限 8 MB，紀錄很大時快照少於 7 份；v1 標籤不能刪；Chrome 關著時跑完的專注，下次開 Chrome 時記為完成。

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
備註
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
- 我沒有做任何帳號、註冊、上傳、部署、付款；兩個 repo 都只在本機，沒有 remote。
- 這封信的副本：Obsidian「Projects/chrome web extension/launch/batch-1.md」。每天的建置紀錄在「daily analysis/2026-12-08.md」的「建置進度」。
- 有問題回這封信就好。

cws-ext-build 排程（Claude）
```

Sent 2026-12-08 via Gmail, message id `1a256f06232f4a96`, to the owner only. The sent text differs from the copy above in form only: the two Data-usage tables were written as bullet lists (plain-text mail), and the Focus site step names the image paths (`/assets/focus/`: icon128.png, screenshot-1..3.png) instead of pointing to owner-steps.md.
