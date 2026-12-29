# 備忘：錄 gittu

每一支 gittu 的片都會遇到的事。來源：第一支 gittu 片（2026-12-10～12-11，gittu v0.3.0）的 `HANDOFF.md` 第 5、9、11 節。
某一支片自己的事（錄哪幾幕、哪一版）寫在那支片的 `memo.md`。

## 沙盒與示範資料

- 一律在沙盒裡錄：`HOME`、`XDG_CONFIG_HOME`、`GITTU__CONFIG`、`GITTU__STATE` 都指到片子資料夾的 `work/home`。少一個就可能寫到
  使用者真的 `~/.config/gittu/state.yaml`。
- 示範資料是虛構的 repo `tidepool`，人名虛構（Mira Chen、Tom Okafor、Lena Fischer），信箱用 `example.com`；不帶任何個人的 git
  設定（名字、信箱、簽章、alias）。
- 示範 repo 的 bare origin 用 `git init --bare -b main` 建；沒指定分支時 HEAD 指到 master，clone 會跳警告。

## gittu 自己的行為（照實錄，不是錯）

- 一塊一塊解衝突的畫面是 MINE 在上、THEIRS 在下：這是 gittu 的設計，跟寬度無關。
- `h` `l` 在 gittu 是切分頁；片尾的共用旁白不說它做什麼。
- toast 會自己關掉：SUCCESS 約 2.3 秒、WARNING 約 4.3 秒。git 指令（pull、merge、解完衝突）之後 VHS 會掉格，toast 在錄影裡只留
  1.5 到 3 秒。不拿 toast 當鏡頭目標、也不點亮它；要讓人看到 toast 出現的位置，鏡頭在按鍵前先到。
- 不按「也許有東西可關」的 `Esc`：toast 已經自己關了的話畫面不會變，量不到那個鍵的時間。
- 打 commit 標題：`c` 之後等 0.7 秒、`Enter` 之後等 0.4 秒；等得更短，字會打在表單開好之前。
- 會重新編號的清單（解掉一個衝突，Conflict 2 變成 Conflict 1）：框跟著游標那一列，不跟著名字。
- tag 前面有 Nerd Font 的標籤圖示。在畫面上找 tag 時連圖示一起寫，不然會找到 commit 訊息裡同樣的字。

## 已知的產品問題（片子繞開）

- 重新讀取 repo 之後，[3] 的游標不跟著 [2] 游標所在的分支走。兩種重現：在落後的分支上按 `p`；commit 完按 `2` 回來。繞法：
  `p` 之後馬上 `j` 移一下；按 `2` 之後不框 [3]。
  - tdp panel.13 已補上這條規定（使用者 2026-12-28 選 A，檢查清單 panel-201）：清單重新讀取後，cursor 還在同一筆、那一筆卻
    變了，明細與寫那一筆名字的 label 要立刻換成它現在的樣子。〔terminu 2026-12-28〕
  - 修法在 terminu-go v1.3.13（tdp v1.3.10，2026-12-28 發布），但不是升上去就好：lib 看不出那一筆有沒有變，要 gittu 在分支清單
    的每一列填 `Row.Rev`（例：分支的 tip commit）才會跟著換。〔tgo v1.3.13 的 CHANGELOG〕
  - **gittu 這一輪要等修好 panel.13 的那一版發布後再錄**：gittu 換上 terminu-go v1.3.13、填好 `Rev`、發版之後，才用那一版 gittu
    重錄；在那之前不開始錄。錄之前照上面兩種重現試一次，[3] 要自己跟著換。用修好的版本錄完後，上面兩步繞法從這份備忘拿掉。
    〔使用者 2026-12-28 選 A，terminu 轉〕
  - **改成現在就錄，不等發版**：用本機編的 gittu 錄（已經換上 terminu-go v1.3.13、填好 `Rev`），不等 tdp、terminu-go、harness
    與 gittu 發版；那幾個版本之後另外發。錄之前照樣照上面兩種重現試一次，[3] 要自己跟著換；錄完照樣拿掉兩步繞法。
    〔使用者 2026-12-28，terminu 轉；取代上一條的「發版之後才錄」〕

## 片尾

- 第一張靜止畫面之前，focus 放在歷史 panel [3]：清單長，移動鍵看得出變化。
- 數字鍵按 `2`、`5`，再按 `3` 回到歷史。不按 `1`：它會把 [3] 換成 DIFF、[4] 換成 HISTORY，[5] 就不見了（2026-12-10 試過）。

## 名字

- gittu 念 GIT-too，要蓋掉 Kokoro 自己的念法。
