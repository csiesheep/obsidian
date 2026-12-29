---
title: 【AI 心得】HN 上一千八百分喊「該離開 Claude 了」?我數了自己綁在上面的東西：遊戲斷線照跑，90 個排程會全停
target_chars: 1500+
category: AI
status: private (WP post 1050), waiting for owner, 2026-12-29
images: img/42/
sources:
  - https://news.ycombinator.com/item?id=51093837 「Time to DeClaude」(HN 1,876 points, 462 comments at 2026-12-29 ~06:00 PST; read via hn.algolia API: first 25 of 87 top-level comments, cut to 300 chars; most top comments criticise the site's LLM-like design, some say Anthropic and OpenAI trade places, some say they never relied on one vendor)
  - https://de-claude.net/ (read 2026-12-29 via web-fetch agent, partly from the agent's model summary; no byline, calls itself an independent community tracker; news items dated 12-19 to 12-22; main triggers: planned block on pretraining-research help in the next Opus, account suspensions; recommends recording which model answered, trying a non-sensitive coding task in another tool, backups/export, checking renewal dates; names ChatGPT/Gemini, Codex/OpenCode, Ollama/LM Studio, DeepSeek/OpenRouter; quotes Anthropic transparency report numbers 11.4M bans / 398K appeals / 42K overturned, says they cannot show an error rate; does NOT mention the device check)
  - https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude (read in full 2026-12-29 via web-fetch agent; Anthropic help center, no byline; test 2026-12-15 to 12-27 in Claude Desktop, fewer than 10% of Free/Pro/Max/Ultra accounts; not Team/Enterprise/API/Claude Code in terminal; collected hashed machine IDs, serials, TPM keys, hardware, OS, encryption/antivirus status, VPN/proxy, timezone/language/country, remote access/managed, presence of certain tools; says no chats/documents/typed text; test ended for everyone, data being deleted, code "broader than the test required"; fixed versions stable 20.3155.2 etc.; a file named Umber Finch does not by itself mean the check ran)
  - https://news.ycombinator.com/item?id=51097445 「Removing a fraud prevention test from Claude」(HN 882 points, 628 comments; read first 25 of 161 top-level comments cut to 300 chars: many say "sorry we got caught", complain the FAQ does not answer whether your account was included, some say this is the same as e-commerce anti-fraud fingerprinting)
  - https://news.ycombinator.com/item?id=51093851 「Check if Claude Desktop's hidden device check ran on your computer」(HN 1,038 points, 348 comments; read first 25 of 40 top-level comments: several point out the irony of running a stranger's script to check; some compare to game anti-cheat)
  - https://github.com/LayoutXML/Umber-Finch-check (read 2026-12-29 via web-fetch agent; Python script reading local Claude Desktop records; looks for umber-finch.json / -2 / -3 and a log line; missing files do not prove nothing happened since logs rotate; author tested only on a Mac)
  - https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner (fetch refused; not used)
  - own check 2026-12-29: find for files named umber-finch* under %APPDATA%/Claude and %LOCALAPPDATA%/Packages/Claude_pzs8sxrjxfjjc → none; no log hit for 'umber-finch'; did NOT run the GitHub script
  - git: china_life 1,333 commits (first 2026-10-16), 1,194 with "Co-Authored-By: Claude"; hub 568 (first 2026-10-29), 496; zhensha 289 (first 2026-12-03), 209; total 2,190 / 1,899
  - C:/Users/sheep/.claude/scheduled-tasks: 90 folders; 79 SKILL.md mention Chrome; 38 mention gemini-api or comfy
  - C:/Users/sheep/.claude/skills: 34 folders; agents: 7 files; memory: 27 files
  - china_life worker/bio_api.js: BIO_MODEL = 'claude-haiku-5-5'; docs/design.md §98.18 item 9 (timeout, failure, cap → quietly fall back to the game's own biography, no error shown), item 8 (daily cap)
  - earlier posts: ?p=959 (34 個 skill), ?p=860 (沒有變輕鬆), ?p=843 (10 款遊戲), ?p=931 (升官成架構師)
owner_check:
  - HN 三串留言我每串只讀了前 25 則、每則截短；留言全部轉述。
  - de-claude.net 有一部分是 web-fetch agent 的摘要，不是我逐字讀的；The Verge 那篇讀不到，沒用。
  - 「我在自己 Windows 上找不到 umber-finch 檔案」：只用 find 找檔名，沒跑那支腳本；README 說檔案不在不代表沒跑過，Anthropic 也說有檔案不代表收過資料。你要不要寫這段，請你決定（這是你電腦的事）。
  - 「Co-Authored-By: Claude」的 commit 數不等於「AI 寫的程式比例」：那行是 session 自動加的，含 land/merge commit。
  - 90 個排程資料夾裡可能有停用的；我沒逐個看是否還在跑。
  - 「Claude 斷掉時排程會全停」是推斷：排程都在 Claude 桌面 app 裡跑，但我沒實際試過斷線。
  - skill／記憶「帶得走但要重寫多少不知道」是推斷，沒有試搬過。
  - 文中「我」的看法句（例如「我比較在意的是……」）是草稿口吻，請改成你自己的或刪掉；你對這次事件怎麼想，檔案裡沒有，我沒寫。
---

## 一個叫你「取消訂閱」的網站

今天早上 Hacker News 第一名，是一個網站：〈Time to DeClaude〉。
1,876 分、四百多則留言。

網站自稱是社群追蹤站，沒有署名。
它的主張很直接：大家來取消 Claude，把工作搬到別家。
（網站連結：[de-claude.net](https://de-claude.net/)）

同一天，前幾名還有兩串：
一串是 Anthropic 自己的說明〈Removing a fraud prevention test from Claude〉，882 分；
一串是有人寫了小工具，讓你查 Claude 桌面版的「隱藏裝置檢查」有沒有在你電腦上跑過，1,038 分。

我第一個反應是：
真的嗎?要搬家?
第二個反應比較實際：
如果真的要搬，我搬得走嗎?要搬多久?

---

## 來源說了什麼

先把三個來源分開看，因為它們其實講的是不同的事。

**1. DeClaude 網站**
它主要在意的，不是裝置檢查（網站上根本沒提到這件事）。
它在意的是：下一版 Opus 預設不幫忙做「預訓練研究」，還有帳號被停權。
它引了 Anthropic 透明度報告的數字：上半年停了 1,140 萬個帳號、39.8 萬件申訴、4.2 萬件被翻案。
但它自己也老實說：這些數字是四捨五入的，看不出誤判率。

它的建議我覺得反而很工程師：
記下每次是哪個模型回答的、拿一件不敏感的程式工作去別家工具試試、備份、匯出資料、看清楚續約日期。
（它也提醒：換工具不等於取消訂閱，帳單要自己去關。）

**2. Anthropic 的說明**
12 月 15 日到 27 日，Claude 桌面版對少於一成的 Free、Pro、Max、Ultra 帳號做了一個「防詐測試」。
Team、Enterprise、API 和終端機裡的 Claude Code 沒有跑。
收的東西包括：雜湊過的機器 ID 和硬體序號、硬體型號、作業系統、有沒有開磁碟加密和防毒、有沒有用 VPN、時區語言國家、電腦是不是被遠端操作。
他們說沒有讀聊天、文件或打的字。
現在測試全部關掉、資料在刪、程式碼更新後移除。
最讓人在意的一句是他們自己承認，那段程式碼「broader than the test required」（比測試需要的範圍更大）。

**3. 查檢查的小工具**
一個 Python 腳本，去翻 Claude 桌面版留在你電腦上的紀錄檔，看檢查跑到哪一步。
作者自己也寫：檔案不在，不代表沒跑過，因為紀錄會輪替。

---

## 大家在吵什麼

我每串只讀了前 25 則留言，而且每則只看開頭，所以以下是很粗的印象：

- DeClaude 那串，前排很多人不是在討論要不要走，而是在笑這個網站本身「看起來就是 AI 一次生出來的」：字太多、按鈕太多。
- 也有人說，這次反彈這麼大，代表太多人把一家公司當成唯一選擇；他自己一整年都在兩家之間換來換去。
- 防詐測試那串，很多人覺得是「被抓到才道歉」，也有人抱怨 FAQ 自問「我的帳號有沒有被測?」卻沒有回答。
- 另一邊也有人說：電商網站拿來防詐的裝置指紋，收的東西差不多，沒那麼誇張。
- 還有人吐槽：不信任 Anthropic，卻願意從網路上抓一支陌生人的腳本直接跑。

最後這點我覺得很好笑，也很真實。
所以我沒有跑那支腳本。

---

## 我的 n=1：數一數自己綁了多少

我們的遊戲、排程、寫文章的流程，幾乎都是在 Claude 上做的。
所以「要不要走」我先不回答，先回答一個比較小的問題：
**如果明天 Claude 不能用了，哪些東西會停?**

我翻了檔案，數字如下：

| 東西 | 數字 | Claude 不能用的那天 |
|---|---|---|
| 已上線的遊戲（生在中國） | 程式裡只有 1 個地方呼叫 Claude API（AI 一生小傳卡，`claude-haiku-5-5`） | 遊戲照跑；小傳卡退回遊戲自己寫的生平 |
| 三個遊戲 repo 的 commit | 2,190 個裡有 1,899 個帶 Claude 的共同作者簽名（約 87%） | 程式碼都在 git 裡，還是我的；之後誰來改是另一個問題 |
| 排程任務 | 90 個資料夾，其中 79 個會用到 Chrome | 全部在 Claude 桌面版裡跑，會全停（推斷，沒試過） |
| skill／agent／記憶筆記 | 34 個 skill 資料夾、7 個 agent、27 則記憶 | 都是 markdown，帶得走；但是寫給 Claude Code 讀的，換工具要改多少不知道 |
| 圖和影片 | 38 個排程用 Gemini 或本機 ComfyUI | 不受影響 |

![搬家難度：遊戲照跑，排程全停](img/42/declaude-inventory.png)

最意外的是第一列。
生在中國的小傳卡，在設計文件裡（§98.18）早就寫了：
逾時、失敗、超過每日上限，一律「安靜退回遊戲自己的生平」，不顯示錯誤。
當初這樣寫，是為了 API 會失敗、會花錢。
沒想到同一條規則，剛好也是「供應商不見了」的備案。

真正會痛的是第三列。
90 個排程，從發文、回覆、統計到每天寫這篇草稿，全部住在同一個桌面 app 裡。
遊戲本身不怕斷，**做遊戲、推遊戲的流程**才怕斷。

---

## 那這次的檢查，有沒有在我電腦上跑?

我只做了一件很保守的事：
在這台 Windows 的 Claude 資料夾裡，找有沒有叫 `umber-finch` 開頭的檔案，也翻了紀錄檔有沒有這個字。
結果是：找不到。

但這代表什麼?老實說，不多。
小工具作者自己說，檔案不在不代表沒跑過；
Anthropic 則說，有那個檔案也不代表收過資料。
兩邊都說「看檔案不準」，那我就不下結論。

---

## 誠實的限制

- n=1。我們只是一個人加一堆排程的小工作室，不能代表公司或團隊的處境。
- 三串留言我各讀了 25 則，四百多則的討論我沒讀完。
- 排程「會全停」是推斷，我沒有真的把 Claude 斷掉試試看。
- skill 和記憶「帶得走」也是推斷，沒有真的搬到別的工具上跑過一次。
- 「87% 的 commit 有 Claude 簽名」不等於 87% 的程式是 AI 想的；那行是 session 自動加的，也包含合併用的 commit。
- 這篇不討論 Anthropic 做得對不對。那是另一篇，而且我沒有比留言區更多的資訊。

---

## 一句話

要不要離開一家 AI 公司，我還沒有答案；但「離開要多久」這題，數一數就有答案了：遊戲幾乎不用搬，流程要搬很久。

以前寫過一句：「最大的風險來自無知，要減少風險就是要減少不確定的因素。」（〈如何減少寫程式的風險〉）
這次的不確定因素，不是 AI 會不會變壞，而是我不知道自己綁了多少。
現在知道了，下一步大概是照 DeClaude 那個網站說的：挑一件不敏感的小工作，拿去別家試一次，量一下要花多久。

遊戲斷線照跑，歡迎來玩：[生在中國](https://games.csiesheep.com/china_life/)，其他遊戲在 [小羊遊戲間](https://games.csiesheep.com/)。

之前寫過的相關文章：

- [AI 外掛偷偷把你的點子寄出去?我翻了自己的 34 個 skill](https://csiesheep.com/?p=959)
- [你被「升官」成架構師了：從 HN 一篇爆紅的文章，看我們怎麼管 AI](https://csiesheep.com/?p=931)
- [一個人用 AI 做了 10 款網頁遊戲：分工、驗證與踩過的坑](https://csiesheep.com/?p=843)
- [用了 AI，我沒有變輕鬆](https://csiesheep.com/?p=860)

有錯請指正 :)

#vibecoding #DeClaude #供應商鎖定 #遊戲斷線照跑 #排程先哭
