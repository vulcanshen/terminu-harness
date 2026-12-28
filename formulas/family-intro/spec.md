# 已經定了的事：terminu 家族的介紹片

這份配方做的片：terminu 家族一個成員的 YouTube 介紹片，最後接家族共用的片尾 About terminu。這一頁寫**每一支都一樣、不用每支片
問**的事，與界線。數值、順序、交片前的檢查在 [rules.md](rules.md)；某一個成員每支片都會遇到的事在 `memo-<成員>.md`。

Vorge 照它的 guard.md：這一頁規定了的照做、不再問使用者；這一頁沒寫到的，照 guard.md 問。照這一頁做的事，在片子的紀錄裡寫是
哪一節（例：「spec 3」）。

出處標在每一條後面：
- 〔使用者 日期：「原話」〕：使用者說過的話，逐字。
- 〔使用者 2026-12-01，PLAN Qn〕：使用者在 terminu 定的；原檔是 terminu 的 `.local/family-video/PLAN-2026-12-01.md`，英文摘要，
  不是原話。
- 〔terminu〕、〔vorge〕：那個 session 照 tdp 或做片的經驗給的，使用者看過成品。
- 〔Vorge 歸納〕：做 gittu 那支片時，從使用者的回饋歸納的。
- 〔harness 提的〕：harness 加的，使用者還沒逐條看過。

## 1. 這份配方給誰用

- **只給家族成員**：go.mod 的 module 在 `github.com/vulcanshen/` 底下才用；照 tdp 做、但不是家族成員的 app 不用這份配方。
  〔使用者 2026-12-11 在 harness 選的：「只給家族成員」〕
- **哪些成員做片**：GitHub 個人頁與網站上列的成員，也就是 tdp README 的家族表扣掉刻意不列在個人頁與網站的 kamonu、demou；名單
  由 terminu 管。〔使用者 2026-12-01，PLAN Q1；kamonu、demou 不列在個人頁與網站是使用者 2026-11-04 定的〕
  例（2026-12-01）：kbu、filu、sshu、webu、locku、ccdrawu、hostu、catu、tetru、gittu、boxu；clerk 不是家族，ccodu 還沒公開。
- **全部用同一版 Vorge 與同一版配方重做，gittu 也重做**；2026-12-11 用舊版 Vorge 做的 gittu（整支第 14 版）不算定稿。gittu 先做，
  做好的那支當其他成員的對照標準片。〔使用者 2026-12-28（terminu 轉）：「我們都用最新 vorge 重作吧, 這種東西大概也只會作這一次」〕
- **每支片由那個成員在自己的 session 做**，terminu 的 session 同時開著，做最後的風格把關。〔使用者 2026-12-28，terminu 轉〕
- **片尾要等成員跟上 tdp**：成員照的 tdp 要有片尾用到的每一節（spec 6），例：`<` `>` 是 tdp v1.3.6 的 screen.9，要
  terminu-go v1.3.8 以上。沒跟上的成員先升版再錄。〔harness 提的，照 terminu 的觀察〕
- **只有一個有編號的 panel 的成員**（例：tetru 的主畫面）：片尾的數字鍵與 `<` `>` 兩段沒東西可示範，旁白卻是共用的。這種成員
  先不做片尾，等它有一個畫面有兩個以上有編號的 panel（其中兩個左右並排）再錄；共用層只有一份，不另做少這兩段的版本。
  〔使用者 2026-12-28 在 harness 選的：「等成員有了再做」〕

## 2. 這種片

- **給誰看**：已經在用那個 app 前面那個工具（git、kubectl、ssh……）、但還沒用過這個 app 的人。旁白不解釋那個工具本身。
  〔使用者 2026-12-01，PLAN Q13〕
- **多長**：講 app 的部分 3 到 5 分鐘，只講主要的幾件事，細節留給 README；後面接片尾，自成一章。標題與說明欄講長度時把片尾
  算進去。〔使用者 2026-12-01，PLAN Q2、Q3、Q9〕
- **示範哪幾件事**：每支片跟使用者談（不在這一頁）。只示範那一版 README 寫了的事，章節標題不講得比 README 大。〔Vorge 歸納〕
- **錄哪一版**：發布出去的那一版（例：Homebrew 裝的），不是自己編的 `dev`；片子的紀錄寫下這個版本。〔Vorge 歸納〕
- **畫面照實**：可以推近、壓暗周圍、加框，但不提亮或改產品自己的顏色；產品沒有焦點的 panel 字偏暗，照實。〔使用者
  2026-12-11：「我覺得不用動了」（回「字偏暗要不要提亮」）〕
- **做片時發現的產品問題只記下來**，不為了片子改產品。觀眾看不懂產品的行為時，先查鏡頭有沒有切掉焦點，再查 tdp 與程式，最後
  才提改產品；改產品要產品的主人點頭，tdp 的缺口經 terminu 回報。〔vorge，2026-12-10、12-11；使用者 2026-12-11：「我選 (A),
  先這樣錄」（只改取景）〕

## 3. 聲音

- **旁白用合成的聲音**：Kokoro-82M 的 af_heart，語速 1.0，英文；每支片與片尾同一個聲音。**不用任何人的聲音**，所以不必問誰的
  同意。content 的 `narration` 寫 `who`：Kokoro af_heart（合成），`consent`：本頁第 3 節加上面這句的出處。〔使用者 2026-12-01，
  PLAN Q4、Q5〕
- **發音**：terminu 念 TER-mi-noo（Kokoro 自己就念對）。成員的名字怎麼念每支片試、跟使用者定，寫進那個成員的備忘（例：gittu 念
  GIT-too，要蓋掉 Kokoro 的念法）。〔使用者 2026-12-01，PLAN Q6、Q14〕
- **配樂**：家族的配樂（`family/score.py` 寫好音符、在 GarageBand 裡匯出），全家族一個聲音；片尾的配樂同一套、比本片安靜。
  〔使用者 2026-12-01，PLAN Q9、Q10〕
  - 2026-12-28 換成顫音琴與低音提琴的那一套（G 大調，帶一點爵士和聲；三個試聽裡的 C），換掉原本的合成器配樂：使用者說原本的
    「結尾音樂很怪，很像廣播結束」，也想要「不只有機器音」。〔使用者 2026-12-28：「我選 C」（terminu 轉）〕
  - 聲音只在 GarageBand 裡做出來，不在 GarageBand 外面讀它的取樣；做出來的聲音檔（匯出檔、片尾的整段聲音、只有配樂的檔）不進
    git，只放在 harness clone 的 `.local/family-intro-sound/`。做法與理由在 rules.md 第 4 節「配樂怎麼做出來」。〔使用者
    2026-12-28 選的（terminu 轉）：匯出選 A、聲音檔只放本機選 A；位置：「放在 harness .local 裡面」〕
  - GarageBand 的畫面由 session 操作，只有匯出（Share → Export Song to Disk）由人按：Claude 操作畫面的工具不准按 Share 選單。
    〔使用者 2026-12-28：「讓 session 操作畫面」；匯出要人按是 harness 照做時碰到的〕
  - 片尾的整段聲音定案：`terminu-outro-sound-2026-12-28.wav`，使用者看過配上片尾畫面的預覽後定的，照原樣用，不再改。
    〔使用者 2026-12-28：「片尾配樂可以，就用這版」（terminu 轉）〕
- **英文**用英式拼法（colour、practise），跟家族的 README 一樣；每一版新寫的句子給獨立代理盲審。〔Vorge 歸納〕

## 4. 字幕

- 字幕**不燒進畫面**，另出英文與繁體中文的字幕檔。英文字幕跟旁白稿逐字一樣。〔使用者 2026-12-01，PLAN Q11、Q12〕
- 繁中照語意翻譯，用詞跟那個成員的 README-zh_TW 一致；畫面與旁白都定了再請使用者看繁中。〔使用者 2026-12-11：「繁中還沒看,
  等整個影片都確定在搞字幕」〕

## 5. 錄影：什麼能入鏡、環境能不能動

- **只用虛構的資料**：人名虛構，email 與網址用 `example.com`；畫面、字幕、上傳文字不能出現真的機器名、登入名、家目錄路徑、
  信箱、私人的字（例：工作用的網域）；出現的網址只能是 vulcanshen 在 GitHub 上的公開位址。〔Vorge 歸納〕
  - 掃描用的允許清單（`family/look.json` 的 `realdata.allowed`）寫成不帶成員名字的一條 `vulcanshen/[a-z0-9-]+`：任何一個成員的
    repo 都算。代價是任何 `vulcanshen/` 開頭的位址都不會被掃描擋下。〔harness 提的，2026-12-11〕
  - 私人的字清單只放在本機、不進 git，不寫進這份配方。
- **不碰使用者真的東西**：每次錄影都在沙盒裡跑，`HOME`、`XDG_CONFIG_HOME` 與 app 的 E3 環境變數（`<APP>__CONFIG`、`__STATE`、
  `__DATA`、`__CACHE`，tdp E3）都指到片子的工作資料夾；成員的 repo 只讀；使用者自己的設定與狀態檔錄影前後一模一樣。絕不碰
  `/etc/hosts`、`~/.ssh`、`~/.claude`、公司的 k8s 與 docker。〔Vorge 歸納；使用者 2026-12-01，PLAN Q8〕
  - app 會寫的檔要全部能用它自己的環境變數導開（例：hostu 的 hosts 檔指到片子資料夾裡假的 hosts 檔）；做不到的成員先不錄，
    經 terminu 回報缺口。〔harness 提的〕
- **錄影從清空的環境開始**：只導開 `HOME` 與 E3 的變數不夠，使用者 shell 裡繼承下來的變數照樣生效（`KUBECONFIG`、`DOCKER_HOST`、
  `DOCKER_CONTEXT`、`SSH_AUTH_SOCK`、`GIT_CONFIG_GLOBAL`、`GIT_AUTHOR_*`、`GIT_COMMITTER_*`）。錄影與重播用 `env -i` 開始，只帶
  `PATH`、`TERM`、`LANG` 與沙盒的變數；做不到時把這些變數逐一 unset。〔terminu 2026-12-28〕
- **ssh 要另外隔開**：系統的 ssh 不看 `HOME`，照樣讀真的 `~/.ssh`。要用 ssh 的成員（sshu，或任何走 ssh 的 git 操作）包一層指令：
  `-F /dev/null`、自己的 `UserKnownHostsFile`、不帶金鑰、不用 agent（`SSH_AUTH_SOCK` 清掉）。〔terminu 2026-12-28〕
- **要使用者先準備好環境的成員**，準備好之前先不錄：〔terminu 2026-12-28；使用者 2026-12-01，PLAN Q8〕
  - ccdrawu：完全假的 Claude 家目錄。它 README 的 demo 絕不重錄，因為範例家目錄連到真的 `~/.claude`，做影片有同樣的風險。
  - kbu：只對使用者準備好的沙盒叢集錄（例：kind），`KUBECONFIG` 指到那個叢集，絕不用公司的 kubeconfig。
  - boxu：只用使用者給的示範容器環境。boxu 會自己找本機的容器環境，可能直接連到預設的 socket（例：`/var/run/docker.sock`），
    錄之前確認它看不到真的容器環境。
  - 公司的 k8s namespace 與 docker 容器就算一閃而過，也不能出現在畫面上。
- **不用 sudo。**〔terminu 2026-12-28〕
- **不把按鍵送進使用者自己的 tmux 窗格**：會跟使用者正在打的字互相干擾。錄影用 VHS 自己的終端機，重播用另外開的 tmux。
  〔terminu 2026-12-28〕
- **沒有人要登入**：示範都在沙盒的假資料上，不登入任何帳號。

## 6. 片尾 About terminu

每支成員片最後都接這一段，自成一章（About terminu／關於 terminu），YouTube 的 end screen 放在這一段。

- **內容**：〔使用者 2026-12-10：「去 demou 練習太奇怪了，應該是直接使用當前示範的那個成員，去使用 basic 的操作，這樣就會有，
  操作都一樣，但是用不同 app 作示範的效果」；之後依序加的：「h/j/k/l/u/d/gg/G/</>, 這些也算是基本操作，應該要在這部份說明
  出來」「還少數字切換 panel focus (我剛忘了)」「q 呢？沒有 q 啊」；定稿：「我覺得這個片尾可以了」〕
  1. 章節卡 About terminu（沒有號碼）。
  2. 這支片的成員自己示範家族共用的鍵，依序：`j` `k` → `u` `d` → `gg` `G` → `l` `h` → 數字鍵 → `>` `<` → `Space` → `Esc` →
     `?` → `Esc` → `q`（app 關掉，直接接家族卡）。
  3. 家族說明卡：一份公開的規格（terminu design）加一個共用的程式庫（terminu-go），所以每個 app 的操作都一樣。
  4. 播放清單卡，最後一句「When in doubt, press Space.」。
- **共用的**（`outro/`，每個成員原封不動用）：旁白稿、三張卡、按鍵的時間表、配樂。共用層不放任何成員的東西：旁白不念成員的
  名字、不講選單裡有什麼，只講每個 app 都成立的事；不放會過期的東西（版本、成員數、名單）。〔使用者 2026-12-01，PLAN Q3；
  2026-12-10 經 terminu、vorge〕
- **成員自己選的**（寫在片子資料夾，不改共用層）：開始前先按的鍵、先停在哪個 panel；數字鍵按哪幾個（每按一下 focus 都要換位置，
  最後回到示範移動鍵的那個 panel）；示範 `<` `>` 的畫面要有左右並排的 panel（全寬的 panel 按 `>` 只會跳提示，旁白就對不上）。
  〔terminu 經 vorge，2026-12-10〕
- **不放的鍵**：`Tab`、`Enter`、`!`。〔使用者 2026-12-10：「tab,enter,! 不加」〕
- **鏡頭不推近**，選單靠 app 自己變暗的背景加鍵帽讓人看到。〔使用者 2026-12-10：「要拉近也應該要拉平均吧，這樣感覺反而歪掉……
  我是覺得不需要拉近」〕
- **不空著放 end screen**：旁白講完只留 3 到 4 秒。〔使用者 2026-12-10：「00:49~00:59 整整 10 秒沒做事?」〕
- **靠 tdp 的哪幾節**：K12（`j|k`、`u|d`、`gg|G`、`h|l`）、K1（數字鍵、core key 全 app 不變）、screen.9（`<` `>`）、K5（`Space`）、
  K4（`Esc` 一次一層）、K6（`?`）、K9（`q`），以及 tdp README 的三句（片尾第 1、2、15 句與家族卡直接引用）：「terminal UIs you
  can use without reading the docs」「a handful of keys that mean the same thing on every screen of every app」「When in doubt,
  press Space.」。tdp 改了這幾節的鍵或說法、或 README 改了這三句，共用的旁白與卡片就要重做。〔harness 提的；README 的三句是
  terminu 2026-12-28 補的〕
- 片尾怎麼做、數值與接法在 rules.md 第 5 節。

## 7. 上傳

- **使用者自己上傳**。做片的一方只準備檔案（影片、兩種字幕、標題與說明欄、縮圖）與上傳的步驟，不碰帳號；上傳時一次給一步。
  〔使用者 2026-12-11：「gittu 上傳你不用管了」〕
- **標題**每支片跟使用者談（例：「gittu: a git client for the terminal」，繁中「gittu：終端機的 git 工具」）。
- **說明欄**的順序、家族那一句、誠實聲明的三句在 rules.md 第 7 節，每支片照用。誠實聲明寫在說明欄、三件都要有（app 的畫面是
  實機錄影、畫面上的資料是虛構的、旁白是 AI 合成的聲音），片尾不另外寫。〔使用者 2026-12-11 在 harness 選的：「說明欄寫三件，
  片尾不加」；取代 2026-12-01 PLAN Q4 的「片尾註明 AI 聲音」〕
- **播放清單**：收進 terminu 的播放清單；清單的第一支就是第一支成員片，不另外做單獨的 About terminu。〔使用者 2026-12-01，
  PLAN Q13；2026-12-11 在 harness 選的：「先不做」〕

## 8. 照樣每次都要問的

配方不能替這幾件事給同意，照 guard.md 每次問：上傳、下載、裝工具、動產品的程式、用任何人的聲音。

## 9. 界線

- **三層**：Vorge 是通用的呈現方式與做片的程式；這份配方是家族的規範與樣子（用料、卡片、配樂、片尾、錄影的規矩、讀 tdp 畫面
  的程式）；每支片自己的（稿子、按鍵、示範資料、名字的念法、上傳的標題）放那個成員的 `.vorge/`。〔使用者 2026-12-11：「通用、
  無產品業務邏輯、只有呈現方式和呈現內容和呈現方法等東西在 vorge，業務內容，家族規範，個人風格等等的設定都在各自的 repo 或者
  harness」；2026-12-10：「對，搬到 harness, terminu 只有principle」〕
- 這份配方是家族影片的正本；terminu 的 `.local/family-video/` 與 gittu 片子資料夾裡的那幾份只當紀錄。〔使用者 2026-12-10；
  terminu 2026-12-28 確認〕
- Vorge 做片時不改配方的檔。做片時遇到配方沒寫到、問了使用者的事，問完請他決定要不要補進配方；要補，告訴 harness 的 session
  （經 terminu），由 harness 改配方。
- 全域的 social-preview、tape-video skill 不動；這份配方用的是從它們複製出來的家族部分。〔使用者 2026-12-10：「那兩份放共用是
  有目的的……只能把屬於 terminu 家族的內容和 domain knownhow 複製過來一份新的，不是搬過來」〕
