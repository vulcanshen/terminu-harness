# 製作規範：terminu 家族的介紹片

順序、數值、交片前要過的關。每一條有編號，交片時照編號報「過了、沒過、怎麼查的」；terminu 的 session 照這份逐條看草稿。
已經定了、不用問的事在 [spec.md](spec.md)，這裡不重寫理由，只寫怎麼做、拿什麼比。

數值的正本是 `family/look.json`（做終端機片的程式讀它）；`theme.json` 是同一套顏色給 Vorge 其他工具用的。兩份對不上時照
look.json。這一頁寫的數字跟 look.json 對不上，也照 look.json，並回報 harness。

## 1. 開工前

- **R1.1 版本**：這一輪用 Vorge 0.9.1 與這份配方（harness 的版本寫在 formula.json 的 `harness`）。做到一半 Vorge 或 harness 更新了，
  停下來問使用者，不自己換版。〔使用者 2026-12-28，terminu 轉〕
- **R1.2 成員跟上了沒**：成員用的 terminu-go 至少 v1.3.8（片尾的 `<` `>`，tdp screen.9）。沒跟上的先升版、發版，再錄。版本
  夠了還不算：成員還有看得到、沒做完的改動（例：模式改名）時，等它下一次發版後再錄，不然片子一上線畫面就跟新版不一樣。這份清單
  在 terminu：開錄前問 terminu 這個成員有沒有看得到、還沒做完的改動。〔使用者 2026-12-01，PLAN Q8 的附註；terminu 2026-12-28〕
- **R1.3 有沒有兩個以上有編號的 panel**：片尾要按數字鍵換 panel、按 `<` `>` 調寬窄，要有一個畫面有兩個以上有編號的 panel，其中
  兩個左右並排。沒有的成員先不做片尾，等它有了再錄（spec 1）。
- **R1.4 字型**：`family/fonts/` 的三個字型（JetBrainsMono Nerd Font 的 Regular、Bold，Tiny5）這台要裝好：錄影與合成畫面照字型
  名稱找系統的字，找不到會默默換字。沒裝就停下來告訴使用者這個資料夾在哪、怎麼裝，不替他裝（spec 8）。
- **R1.5 錄的版本**：發布出去的那一版執行檔，`<binary> version` 印出的版本跟 CHANGELOG 最上面的正式版一樣。

## 2. 片子的資料夾

放在成員 repo 的 `.vorge/<app>-intro/`（例 `.vorge/gittu-intro/`）。不進 git 的東西照成員的 `.gitignore`。

| 檔 | 怎麼來 |
|---|---|
| `plan.json` | 複製這份配方的 `plans/intro.json`，只改兩個鍵：`theme` 寫配方的 `theme.json` 的絕對路徑，加 `formula` 寫 `formula.json` 的絕對路徑（Vorge 要絕對路徑；配方在 plugin 裡，路徑跟著安裝的版本變，所以每次開工都重寫這兩個） |
| content | 跟使用者談的：章節、每個 shot、旁白；`narration` 照 spec 3 寫 `who`、`consent` |
| `memo.md` | 這支片自己的錄影注意事項（示範資料、哪個畫面先停哪裡）。成員每支片都會遇到的寫在配方的 `memo-<app>.md` |
| `film.json`、劇本、上傳文字 | 做終端機片的程式（Vorge 的 `tools/tui-film/`）讀的，格式照它的 README 與 `CUES.md` |
| `handoff.json` | 照第 3 節填，每次開工重寫 |

## 3. 交接檔 handoff.json

Vorge 0.9.1 做終端機片的程式還讀舊的交接檔，不讀 plan（Vorge 的 `handoff.md`）。家族這一層從這裡接上：

| 鍵 | 填 |
|---|---|
| `caller` | `{"name": "terminu family-intro formula", "version": "<harness 的版本>"}` |
| `spec.page` | 這份配方的 `spec.md` 的絕對路徑 |
| `spec.look` | `family/look.json` |
| `spec.fonts` | `family/fonts/` |
| `spec.cards` | `family/cards/` |
| `spec.music` | harness clone 裡的 `formulas/family-intro/family/score.py`（不是裝好的 plugin，見表下） |
| `spec.reader` | `family/reader.py` |
| `spec.narrate` | `family/narrate.sh` |
| `spec.segments.outro` | 這個成員的片尾草稿所在的資料夾（第 5 節做出來的） |
| `spec.segments.outro_sound` | harness clone 裡的 `.local/family-intro-sound/terminu-outro-sound-2026-12-28.wav`（第 5 節） |
| `local.private_words` | 本機私人字清單的路徑；不進 git、不寫進配方 |

路徑一律是絕對路徑，指到裝好的 plugin 裡這份配方的資料夾；只有 `spec.music` 與 `spec.segments.outro_sound` 指到 harness 的
clone（`git clone` 下來的 terminu-harness）。GarageBand 的匯出檔與片尾的聲音只放在 clone 的 `.local/`（第 4 節「配樂怎麼做出來」），
裝好的 plugin 是 repo 的複本、每一版重新複製，放進去的東西會不見；`score.py` 不在 clone 裡就停下來。

`product` 從成員的 repo 讀，成員不用填、也不在別處另寫一份：

| 值 | 從哪裡讀 |
|---|---|
| `name`、`owner` | go.mod 的 module（去掉 `/vN`） |
| `url` | `https://` 加上 go.mod 的 module（去掉 `/vN`） |
| `icon` | `docs/icon.svg`（tdp E6） |
| `version` | CHANGELOG 最上面的正式版（跳過 Unreleased 與 beta） |
| `binary` | 發布出去的那一版執行檔（R1.5） |
| `tagline` | README 第 2 段的第一句（tdp E7） |
| `install` | README 安裝那一段（tdp E7，需求那一節不算）：每個程式碼區塊是一組，`lines` 照原文照順序；`name`、`platforms` 照 README 寫的（小節標題、括號、區塊前的標籤行）；`name_zh` 照 README-zh_TW 同一個位置；前 `look.json` 的 `cards.install.on_card` 組（3）`card: true` |
| `requirements` | 不從 README 讀：`look.json` 的 `cards.install.requirements` |
| `platforms.windows` | `install.sh` 的 `WINDOWS="yes"` |
| `env` | app 的 E3 環境變數名（tdp E3） |

## 4. 數值

| 編號 | 項目 | 值 | 正本 |
|---|---|---|---|
| R4.1 | 成品 | 1920×1080、30 fps；聲音 AAC 48 kHz 立體聲 | plan `frame` |
| R4.2 | 錄影的終端機 | JetBrainsMono Nerd Font、字級 22、內距 24（1920 寬時）、配色 Catppuccin Mocha on crust、底色 `#11111b` | look `terminal` |
| R4.3 | 錄影的列數 | 至少 32（tdp L1 的最小列數）；欄數從錄出來的畫面量，不從字級推 | look `terminal.min_rows` |
| R4.4 | 版面 | 上方窄條 44；錄影 1920 寬、在畫面上高 1000（上下各裁 22 的空邊，字不縮）；最下面 y 1000 起是鍵帽條；角落一行「Real recording · demo data」 | look `terminal.take_h`、`page.corner` |
| R4.5 | 頁面的顏色 | 底 `#05060a`、字 `#eceef2`、灰 `#9aa1ad`、藍 `#7aa8ff`、金 `#f2b753`（tdp `principle/icon.svg` 的金色） | look `page.colors` |
| R4.6 | 顏色的意思 | 金是重點與結論、藍是一般、綠只表示做完了、紅只給警告；不拿顏色做別的用途 | 使用者 2026-12-10 回 vorge 的提案：「改」 |
| R4.7 | 字 | 名字（片頭卡與安裝卡的 app 名、片尾的 terminu）用 Tiny5 加金色光暈；其他要讀的字用 JetBrainsMono、不加特效；不用 Menlo | look `fonts`、`cards.pixel_font` |
| R4.8 | 卡片上最小的字 | 1280 寬的版面上 21（卡片在 1280×720 畫、放大 1.5 倍）；縮到 400 寬還讀得出來 | `family/cards/cards.py` |
| R4.9 | 時間 | 第 0 格是縮圖、0.3 秒；片頭卡 2.5 秒；卡接卡直接切；卡與錄影之間交疊 0.3 秒 | gittu 那支片 |
| R4.10 | 沒事發生 | 整支（本片與片尾）沒有旁白、沒有按鍵、沒有換卡的時間不超過 4 秒 | 使用者 2026-12-10：「整整 10 秒沒做事?」 |
| R4.11 | 鍵帽 | 按的鍵畫在最下面的鍵帽條，最新的在右邊；大寫字母寫成 `Shift G`（不照 `?` 列表的 `G`） | 使用者 2026-12-10：「恩，Shift G 好了, 比較明確」 |
| R4.12 | 響度 | 交出去的檔整支 −16 LUFS、true peak 不超過 −1 dBTP；每句旁白 −17 LUFS（單聲道量）；限幅 0.89 | look `mix`、plan `sound.loudness` |
| R4.13 | 配樂 | 旁白底下一層低的長音（避開 1–4 kHz、比旁白低 15–20 dB、講話時壓下來），句子之間與章節卡上放短的重音；重音的主體（峰值以下 12 dB）不能碰到旁白 | `family/score.py` |
| R4.14 | 字幕 | 英文、繁中各一個字幕檔，不燒進畫面；英文跟旁白稿逐字一樣；兩種語言段數一樣；相鄰兩條不重疊 | plan `subtitles` |

**配樂怎麼做出來**（R4.13 的 `family/score.py`；為什麼這樣做在 spec 3）：

- **聲音只在 GarageBand 裡做**：`score.py` 寫音符（`score.mid`），人在 GarageBand 裡把它匯出成聲音，`score.py` 再從匯出檔剪出
  Vorge 要的兩軌（`bed.wav`、`accents.wav`）。不在 GarageBand 外面讀它的取樣（例：用 AVFoundation 載入它的音色檔）：片子公開放
  在 YouTube，GarageBand 的授權不准在 Apple 軟體預定的用途以外使用它的聲音（原文 "outside the context of its intended use as part
  of the Apple Software"）。
- **聲音檔不進 git**：匯出檔、片尾的整段聲音、只有配樂的檔，都只放在 harness clone 的 `.local/family-intro-sound/`（git 不收）。
  授權准許用它做自己片子的配樂、公開播放，但不准把聲音單獨散布，也不准重新包裝成音效或配樂素材；放在公開的 repo、誰都能拿去
  接在自己影片後面的配樂檔，離這一條太近。repo 只放寫音符的程式與這一節的做法，要時重新做出來。授權也不准拿它的聲音訓練、
  測試或評估機器學習或其他軟體；做片時量響度、對時間是在做這支片的配樂，不在此列（terminu 2026-12-28 跟使用者說明過）。
- **匯出的步驟**（`score.py` 第一次跑會停下來，印出這些步驟與資料夾）：
  1. 資料夾是 `.local/family-intro-sound/garageband/<key>/`，`key` 由片中重音的種類與時間算出來；裡面有 `score.mid` 與
     `sheet.json`。重音改了就是另一個資料夾、要重新匯出；片長比寫音符時長 0～3 秒照樣用（join.py 會拿加長的片長再跑一次），
     變短或長更多就刪掉資料夾、重新匯出。
  2. 在 GarageBand 打開 `score.mid`：它開一個新專案，一個 MIDI 軌一軌，區段上寫著軌名（就是要換成的樂器名）。
  3. 每一軌換成它名字的樂器：String Ensemble、French Horns、Vibraphone、Upright Studio Bass、Orchestral Kit。在左邊 Library 的
     搜尋欄打名字、雙擊結果（Vibraphone 選第二個、Mallet 那一個，不是 Granular Vibraphone）。打完名字**不要按 Return**：Return
     會刪掉選中的軌。音量、聲相、效果都不動（音量與聲相由 `score.py` 加）。
  4. 關掉 Cycle 與節拍器（Metronome）：Cycle 開著只匯出循環的那一段；節拍器開著，它的聲音會一起錄進匯出檔（Count In 不會）。
  5. Share → Export Song to Disk…：檔名 `score`、WAVE、Uncompressed 24-bit，存到第 1 步的資料夾，已經有就取代。匯出的是
     44.1 kHz，`score.py` 讀的時候轉成 48 kHz。
  6. 不存檔，關掉專案。
  7. 再跑一次（本片是 Vorge 的 mix.py，片尾是 `outro/sound.py`）。`score.py` 會查：音符跟 `score.mid` 一樣、匯出檔比
     `score.mid` 新、長到最後一段之後（Cycle 關了）、兩段之間是靜音（節拍器關了）；不對就停下來說要重做哪一步。
- **誰按**：第 2～4、6 步由 session 操作 GarageBand 的畫面；第 5 步要人按，Claude 操作畫面的工具不准按 Share 選單的項目，也不准
  用捷徑鍵或腳本繞過去。操作的視窗放在使用者不會誤觸的工作區（這台是 AeroSpace 的 Y）；關專案時 GarageBand 會在使用者正在用
  的工作區跳出存檔的框與 Choose a Project 視窗，關完把視窗搬回去。
- **音量**：每一種重音的音量（`score.py` 的 `GAIN`）照舊的合成器配樂同一種重音（從重音前 0.1 秒起 1.2 秒的 RMS）。都拿
  GarageBand 的匯出檔量過：`end` 用片尾的（2026-12-28），其他種類用 gittu 重做的那一份（2026-12-29）。`GAIN` 在匯出之後才乘
  上去，改了不用重新匯出。
- **重音多長**（主體是峰值以下 12 dB，從重音的時間算起；gittu 的匯出量的）：title 1.79 秒、chapter 0.77、soft 0.70、hit 0.62、
  tension 0.98、big 1.72、end 1.34。比舊的合成器長很多的只有 soft（0.12）與 title（0.69）；title 在第一句旁白之前。soft 跟著
  畫面放（例：toast 出現時），所以最容易碰到下一句。
- **R4.13 從旁白真正開口的地方量**：那一句在片中的開始加上 words.json 裡它第一個字的開始（TTS 的檔案前面約有 0.3 秒靜音）。
  Vorge 的 mix.py 的「body on speech」是從檔案的開頭算的，它標出來的要照這樣再量一次；主體在開口之前結束就沒有碰到。gittu
  重做的 1-6／1-7 與 4-8／4-8b 都被標過，主體結束後各隔約 0.2、0.3 秒才開口，沒有碰到（2026-12-29，terminu 接受）。
- **跟試聽 C 不一樣的地方**：GarageBand 的 French Horns 是 French Horns+ 的音色，試聽 C 用的是 French Horns Legato。

**呈現方式**（plan 的 beats 之外，每一章裡用的）：鍵帽條、推近並壓暗其他地方、框住講到的字、點一下的圓環、一章做完時角落那一顆
飛到中間打勾再收回原位、回顧時角落那排飛出來展開成清單；畫面先出現、旁白念到關鍵字時才換（`narration-first-picture-waits`、
`change-on-sentence-start-land-on-keyword`）。預告與角落用帶數字的圓圈，排在錄影上方的窄條裡（不是疊在角落的小圓點）。

**不用的呈現方式**（使用者否決過，不要再提）：每章結尾的結論字（`conclusion-line-after-each-part`）、留在角落打勾
（`tick-in-corner`）、中間先跳一顆再縮到角落（`center-tick-then-merge-to-corner`）、左邊的步驟清單（`left-step-list`）、沿著
底部排的項目（`items-along-the-bottom`）、搶眼的轉場；把旁白或配樂樣本單獨給使用者判斷（一律給看得出整支片的預覽）。

**卡片**（畫法在 `family/cards/cards.py`）：
- 片頭卡照 social preview 的版面：家族膠囊、提示字元、icon 加像素字的名字、一句介紹、app 真的畫面斜放。
- 章節卡：小標 `CHAPTER n`（藍）、一句主張的標題（一個關鍵詞金色）、一行灰字副標、淡的大數字。
- 安裝卡：app 的名字；指令照 README 的原文與順序，每組墊一塊同寬的實心深色底板；卡上只放前三組；下面一行灰字是
  `cards.install.requirements`。
- 縮圖：app 的畫面壓暗，兩行大字，第一行白、第二行金；第二行照 README 的說法。

**畫面照實**：推近後，產品自己的焦點所在的 panel、游標那一列、寫著可以按什麼的提示都還在畫面裡；推近前先問「旁白叫人按的鍵是
給哪個 panel 的？那個 panel 在不在畫面裡？」。框要框到旁白講的那一個、在鏡頭裡；整列寬的框推近時會跑出畫面，用只到字寬的範圍。

## 5. 片尾 About terminu

**共用的來源**（`outro/`，每個成員原封不動用）：

| 檔 | 是什麼 |
|---|---|
| `outro/cues.json` | 唯一的來源：每一句念什麼、英文與繁中字幕、每句按哪些鍵、按在哪個字上、三張卡的字、版面、鍵帽、時間的規則、成員要守的規則（`member_rules`） |
| `outro/tts/narration.json` | 給念旁白的程式的輸入（由 cues.json 產生） |
| `outro/tts/final/` | 念好的每一句（`takes/<句>-1.wav`，24 kHz 單聲道）與每個字的時間（`words.json`，字幕與按鍵的時間從這裡來） |
| `outro/timeline.json` | 由 cues.json 與每句旁白的長度算出來的時間表（83.375 秒）；對照用，重新算出來要一樣 |
| `outro/sound.py` | 做片尾的整段聲音：照 `timeline.json` 放上每一句旁白，底下是家族的配樂（`family/score.py`，比本片低 4 dB），寫成 clone 的 `.local/family-intro-sound/terminu-outro-sound-2026-12-28.wav`（旁白加配樂，48 kHz 立體聲 16 位元，83.375 秒）；交接檔的 `spec.segments.outro_sound` 指這個檔；每個成員同一個 |
| `outro/cards/*.svg` | 章節卡、家族卡、播放清單卡 |
| `outro/voice-filter.txt` | 片尾旁白的濾波 |

整段聲音不進 git（第 4 節「配樂怎麼做出來」）。clone 裡沒有這個檔時跑 `outro/sound.py`：第一次會停下來，照第 4 節匯出片尾的
配樂，再跑一次就做出來。不放的：分開的旁白檔與配樂檔（`sound.py` 的工作檔在 `.local/family-intro-sound/outro-work/`）、卡片的
PNG，要時從上面的來源重新產生。

**時間的規則**（`outro/cues.json` 的 `timing`）：

| 編號 | 項目 | 值 |
|---|---|---|
| R5.1 | 章節卡 | 2.5 秒 |
| R5.2 | 第一句 | 片尾開始後 0.6 秒 |
| R5.3 | 句與句之間 | 0.7 秒 |
| R5.4 | 鍵 | 按在它的字之前 0.05 秒；同一個鍵連按隔 0.3 秒；不同鍵隔 0.6 秒 |
| R5.5 | 最後一句之後 | 留 3.5 秒（使用者要的「3 到 4 秒」） |
| R5.6 | end screen | 最後 5 到 20 秒；壓在家族卡與播放清單卡上；卡上的字都在左半邊、y 1020 以內 |
| R5.7 | 沒事發生 | 不超過 4 秒（R4.10） |
| R5.8 | 按 `q` 之後 | 只剩提示字元的畫面停 0.4 秒就接家族卡；不能露出機器名與路徑 |
| R5.9 | 配樂 | 同一套配樂，比本片低 4 dB |
| R5.10 | 接片 | 本片不淡到黑，最後一格直接切到片尾的章節卡；本片最後的重音多留約 2 秒尾音，疊在章節卡底下 |
| R5.11 | 版面 | 跟本片同一個框（R4.4），鏡頭不推近；上方的窄條空著，只有一條線 |

**成員自己的**（片子資料夾，不改共用層；照 `outro/cues.json` 的 `member_rules`）：
- 開始前先按的鍵、先停在哪個 panel（選一個清單夠長、移動鍵看得出變化的 panel）。
- 三下數字鍵各按哪個：每一下 focus 都換到別的 panel，最後回到示範移動鍵的那個 panel；會換掉版面的數字（例：gittu 的 `1`）
  先試過。
- 示範 `<` `>` 的畫面要有左右並排的 panel。
- 鍵的順序照共用層：移動鍵 → `Space` → `Esc` → `?` → `Esc` → `q`（`Space` 選單開著時按 `?` 列出的是選單自己的鍵，所以先
  `Esc`）。
- 錄之前先試按一次：每一個鍵按下去畫面都要變；不會變的鍵量不到時間。

**現況，照實**：
- 每個成員錄自己那一段的程式（照共用時間表按鍵錄成一段、一鍵一鍵對回時間表、配上共用的聲音）還在 gittu 的片子資料夾裡，綁著
  2026-12-11 以前的程式與那台機器的路徑，沒有收進配方。`family/outro.py`（片尾的畫面）也還不能單獨跑：它要借一個成員的片子
  資料夾。gittu 重做時把這幾支改成吃這份配方的版本，交回 harness 收進 `outro/`；其他成員等收進來再做片尾。
- 共用的旁白與卡片這一輪不改稿、不重念：每個成員都用 `outro/` 裡的那一份。配樂 2026-12-28 換成試聽 C（spec 3），整段聲音照
  它重做成 `terminu-outro-sound-2026-12-28.wav`。`outro/cues.json` 改了才重念、重算；換掉整段聲音時，檔名換成新的日期
  （`outro/sound.py` 的 `SOUND`），交接檔跟著改。tdp 改了片尾靠的那幾節（spec 6），共用層要重做。

## 6. 交片前的檢查

怎麼查是 Vorge 的程式；拿什麼比在 look.json 與這一頁。全部過了才交，交片時逐條報：

- **C1** 錄影的列數不小於 32（R4.3），報實際的欄、列數。
- **C2** 畫面、字幕、卡片、上傳文字（標題、說明欄、章節、影片與縮圖的中繼資料）裡沒有真的資料：機器名、登入名、家目錄路徑、
  信箱、私人的字；網址只有 `realdata.allowed` 允許的。本片與整支的字幕都要掃（檔名很像，別拿錯）。
- **C3** 使用者自己的設定與狀態檔，錄影前後雜湊一樣（`film.json` 的 `guard`）。
- **C4** 響度與 true peak（R4.12），量交出去的 mp4（AAC 會把峰值推高約 0.8 dB）。
- **C5** 每一個鍵帽都對得上時間表：報「N 個鍵裡 N 個在一格以內」。
- **C6** 每一個框、圓環與點亮都在成片上、放到最大的那一刻抽一格看過：框到旁白講的那一個、在鏡頭裡、沒有歪；報查了幾個、怎麼
  查的。只靠程式比對「框下面有沒有那幾個字」不算。〔使用者 2026-12-10：「剛剛的那個框線歪掉和項目指示 highlight 位置錯誤的
  事情，也要記下來，之後不能在犯」〕
- **C7** 沒事發生的時間不超過 4 秒（R4.10），報最長的一段在哪。
- **C8** 對時之後被拉長或壓短的段落裡，沒有會動的東西（打字、toast 自己關掉）。
- **C9** 影像與聲音一樣長；接片處沒有黑格、沒有爆音。
- **C10** 字幕：英文跟旁白稿逐字一樣、兩種語言段數一樣、相鄰兩條不重疊（R4.14）。
- **C11** 片尾：R5.1～R5.11，按 `q` 之後那一格、三張卡、end screen 的位置各抽一格看。
- **C12** 跟對照片並排：gittu 重做定稿後，它就是對照片；之後每支片交片前，把同一個位置（片頭卡、預告、一章做完、回顧、安裝卡、
  片尾的家族卡）跟對照片並排成一張圖比結構，不照文字描述比。

影片的檢查不進 harness 的 `check`，也不進 `/terminu:release`：成員發版不會被影片擋下。

## 7. 上傳的文字

說明欄英文與繁中各一份，依序：

1. 這支片回答什麼（一兩句，從觀眾已經在用的工具講起）。成員寫。
2. 「After watching, you'll know:」幾點，一章一點。成員寫。
3. 章節：從時間表產生，最後一行是片尾 `upload.outro_chapter`（About terminu／關於 terminu）。
4. 安裝：照 README 安裝那一段的原文。
5. 需求、設定與完整的鍵：連到成員的 repo。
6. 家族那一句 `upload.family_line`（`{name}` 換成 app 的名字）。
7. 誠實聲明三件 `upload.honest`（`{name}` 換成 app 的名字）。成員可以換成自己的說法，三件都要在：app 的畫面是實機錄影、畫面上
   的資料是虛構的、旁白是 AI 合成的聲音。

英文標題與說明欄給獨立代理盲審；繁中照語意翻譯，用詞跟成員的 README-zh_TW 一致，畫面與旁白都定了再請使用者看。
