---
name: release
description: 發一個 terminu-go app 的新版：先升到最新的正式版 terminu-go（app 已經在 beta 上才算 beta）、make check、照 tdp review 紀錄、列出還沒做的需求、在分支上整理 CHANGELOG，問過使用者才用 merge commit 併進 main、打 tag、push。review 還有不合的不擋，但要使用者確認要發版還是繼續打磨。user 要發版時使用。
argument-hint: [版號，例：v0.3.0、v0.3.0-beta.1]
---

# /terminu:release

發版的規定在家族的 repo 範本（terminu project）的 project.6（CHANGELOG）與 project.7（發布）。2. 升完 terminu-go 之後看 app 照的
tdp（`check` 第一行）：還有 project/（v1.1.10 以前）就用 `tdp_section` 讀 `tdp project.6`、`tdp project.7`；沒有（v1.2.0-beta.1
起，tdp E6 交給 harness）就讀 `harness project.6`、`harness project.7`。下面寫 `harness project.N` 的地方，照前一種的換成
`tdp project.N`。下面是 harness 加的檢查與順序。哪一步沒過就停，跟使用者說卡在哪。照 tdp 做的 app（不是家族成員）的 CHANGELOG 與發布步驟可以自行決定
（harness project.1、tdp 的 E 章開頭）：app 改過的，6.–9. 照 app 自己的寫法；沒改過的跟家族一樣。

1. **工作目錄乾淨，在分支上**：`git status --porcelain` 沒有輸出。不乾淨就停，問使用者要先 commit 還是先收起來。發版的 commit
   放在分支上、不在 main 上（harness project.7）：在工作的分支上就留在那裡；在預設 branch 上就先開一個發版的分支
   （`git switch -c release-next`，5. 定了版號後 `git branch -m release-<版號>`）。下面每一個 commit 都在這個分支上。
2. **升到最新的 terminu-go，`make check` 與 `check` 過**：go.mod 的版本比 newapp「0. 準備」的「要用的 terminu-go」舊
   （`../newapp/SKILL.md`；預設是最新的正式版，app 已經在 beta 上才算 beta，使用者指定的照指定的）時，照 newapp 的「升版」升上去，
   `spec` 改了的 task 照新版做完再往下（user 2026-10-27：app 發版前先升到最新；只改文件的版平常不升，在這裡一起升）。正式版的 app
   不會在這裡被升到 beta。接著 `make check`；有 `release-check` target 就也跑（harness project.7 寫了哪一種警告不算失敗）。再跑
   MCP 工具 `check`，報的問題改到沒有：app 照的 tdp 沒有 project/ 時，家族成員的 repo（範本、目錄、Makefile、CHANGELOG）由它拿
   harness 的範本比；還有 project/ 時，由那一版 terminu-go 的 tdptest 在 `make check` 裡查。
3. **review**：用 Skill 叫 `terminu:review`。它改了 harness-assets 或程式，就 commit，回到 2。
4. **還有不合的、還沒做的**：
   - review.yaml 還有 `accepted: false` 的：列出來（task、reason），問使用者（AskUserQuestion）：**照樣發版**，或**繼續打磨**
     （用 Skill 叫 `terminu:newapp`，從「6. 繼續」接著做；這次發版停在這裡）。不擋，但要使用者選。
   - `check` 的「待做」還有沒做的 task：一起列給使用者看（spec 有、還沒做的需求），只是告知，不擋。
5. **版號**：使用者給了就用；沒給就照 `## Unreleased` 的改動提一個（有新功能升 minor，只有修正升 patch），問使用者確認。
   格式 `vX.Y.Z`；先發 beta 是 `vX.Y.Z-beta.N`（harness project.7）：N 從 1 起，同一個 vX.Y.Z 已經發過 beta 就加一。發過 beta 之後
   發正式版，版號就是那個 vX.Y.Z。
6. **CHANGELOG**：照 harness project.6 把 `## Unreleased` 的標題改成這一版的標題（`## vX.Y.Z — tdp vA.B.C`，beta 是 `## vX.Y.Z-beta.N — tdp vA.B.C`；
   tdp 版本是 `check` 第一行的那一版）。發正式版而上一個正式版之後發過 beta 的：這一段寫上一個正式版以來的全部改動，把那幾個
   beta 段落寫的改動併進來，beta 自己的段落留著（harness project.6）。`## Unreleased` 沒有內容、也沒有要併的 beta 就停，跟使用者說
   這一版沒有寫下改了什麼。
   **升到新的大版號（v2 以上）**：go.mod 的 module 結尾要是 `/vN`（例 v4 是 `github.com/<帳號>/<app>/v4`；harness project.3），跟這個
   標題放同一個 commit 一起改兩樣：go.mod 的 module、所有 import。README 沒有 `go install`（家族不提供，harness project.7），
   沒有安裝路徑要改。`check` 拿 CHANGELOG 最新一版的大版號對 module，分開改中間的 `check` 不會過；已經發過
   v2 以上卻沒帶的，2. 的 `check` 就會指出來，也照這樣改。
   `make check` 與 `check` 過了，commit。
7. **在這台 Mac 上跑 CI 的測試**（harness project.7）：`release.yml` 的 macOS 測試不擋 release，有時也等不到 runner，所以 macOS
   在打 tag 之前在這裡測。在 app 的根目錄跑跟 release.yml 的 test job 一樣的指令，用 CI 會用的那一版 Go（setup-go 讀 go.mod 的
   方式：有 `toolchain` 行用它，沒有用 `go` 行）：`GOTOOLCHAIN=go<版本> go test -race -timeout 30m ./...`（例：go.mod 寫
   `go 1.26.0` 就是 `GOTOOLCHAIN=go1.26.0`）。本機沒有那一版 Go 或模組時會從網路下載；session 的 sandbox 為此跳出要允許的
   提示時，馬上跟使用者說是哪一個提示在等。沒過就停：不打 tag，把失敗的輸出給使用者看。不是在 macOS 上發版的，照樣跑，跟使用者
   說這一版沒有在 macOS 上測過。
8. **問使用者**：給使用者看版號、這一版的 CHANGELOG 段落、review 的結果（合的幾個、使用者選了照樣發的不合項）、7. 用哪一版 Go
   在哪個系統上測過，問要不要發
   （AskUserQuestion）：正式版是把這個分支用 merge commit 併進 main、在 merge commit 上打 tag、push main 與 tag；beta 是在分支上
   打 tag、push 分支與 tag，main 不動。push 之後 `release.yml` 收到 tag 會建置、發 GitHub release、推 Homebrew tap；beta 發成
   GitHub 的 pre-release，不推 tap 與 scoop bucket（harness project.7）。
9. **同意才做**（harness project.7）。tag 一律是 annotated，訊息是 6. 的標題去掉 `## `：`git tag -a <版號> -m "<版號> — tdp vA.B.C"`
   （`git tag <版號>` 打出來的是 lightweight tag，不用）。
   - 正式版：`git switch main`；本機的 main 落後 remote 時先 `git pull --ff-only`（這是跟上 remote，不是併分支）。
     `git merge --no-ff <分支> -m "Merge branch '<分支>': <版號> — tdp vA.B.C"`，不 fast-forward。main 上有分支沒有的 commit 時，
     merge 之後再跑一次 `make check` 與 7. 的測試，沒過就停（merge commit 還沒 push），跟使用者說。在這個 merge commit 上打 tag，push main 與 tag。
   - beta：在分支上 6. 的那個 commit 打 tag，push 分支與 tag。
   - 沒有 remote 就打完 tag 停下，跟使用者說。不同意就停在這裡（6. 的 commit 留在分支上），跟使用者說。
10. **發完**：`git ls-remote origin "refs/tags/<版號>^{}"` 要印出一行（只有 annotated tag 有）；正式版的 tag 指到 main 上的 merge
   commit（`git cat-file -p <版號>^{commit}` 有兩行 `parent`，harness project-40）；`gh run watch`（或給使用者 Actions 的網址）看
   `release.yml` 跑完；`gh release view <版號>` 對照內文是不是 CHANGELOG 那一段，beta 的 `--json isPrerelease` 要是 true。失敗就
   把錯誤給使用者看，不自己刪 tag 或重發。release 不等 macOS 的測試（`test-macos`，harness project.7）：release 發好了、run 卻因為
   它標成失敗時，發版照樣算完成，跟使用者說 macOS 是測試沒過還是等不到 runner，不重跑發版。
