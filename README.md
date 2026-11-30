# Git & GitHub 程式設計工作坊

這個 repo 本身就是簡報教材專案，沒有額外的 `site/` 或 `lab/` repo。

- **簡報原始檔**：`git-workshop.ipynb`（用 Jupyter 或 VS Code 編輯）
- **播放入口**：`index.html`（由原始檔匯出，請勿直接修改）
- **樣式**：`workshop.css`，沿用原教材 Reveal.js simple 白底主題
- **圖片與圖解**：`image/`、`diagram/`、`out/`

## 播放

直接用瀏覽器開啟 `index.html`，或使用 GitHub Pages。Reveal.js 4.0.2 已放在 `vendor/reveal/`，投影片可離線播放；外部參考連結仍需網路。

空白鍵依序往下播放；左右鍵切換章節，上下鍵切換章節內的投影片。Esc 開啟總覽，F 全螢幕，網址 hash 可定位頁面。

## 修改並匯出

首次安裝（Python 3.9 以上）：

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

修改 `git-workshop.ipynb` 後：

```sh
./export.sh
```

Windows 可使用 `py -m venv .venv`、`.venv\Scripts\python -m pip install -r requirements.txt`，再執行 `.venv\Scripts\python export.py`。

每個 Markdown cell 是一頁，`slideshow.slide_type` 決定章節頁（slide）或章節內頁（subslide）。保留原教材的 Jupyter / Reveal.js 架構。

## 教學安排

1. 版本控制、Git 與 GitHub、repository 觀念
2. 安裝、作者身分設定、終端機與 clone
3. 修改 C++ 程式，使用 add / commit / diff / log
4. 建立 dev 分支、加入乘法功能、切換與合併
5. 個人 GitHub repo、remote、push / pull
6. 衝突處理與 Pull Request 為延伸內容

## 課前準備：獨立練習 repo

本 repo 存放教材。學生應 clone **另一個獨立練習 repo**，不必下載整份簡報做程式練習。

- 預設分支設為 `main`，不預先建立 `dev`。
- 起始檔 `main.cpp`：

```cpp
#include <iostream>

int main() {
    std::cout << "Hello, Git Workshop!" << std::endl;
    return 0;
}
```

- 練習 repo 的 `.gitignore` 至少加入 `main`、`*.exe`、`*.o`。
- 在簡報原始檔將 `TEACHER/git-workshop-lab` 換成正式的練習 repo，重新匯出。
- `YOUR_USERNAME` 留給學生替換成自己的 GitHub 帳號。
- 課堂不需要固定 commit ID、預建分支或 `reset --hard`。

## GitHub Pages

新 repo：`https://github.com/chennjustin/pd-git-workshop`

以 `main` 分支根目錄部署 `index.html`。GitHub Pages 網址：

`https://chennjustin.github.io/pd-git-workshop/`

本機整個資料夾只保留根目錄的 `.git`，`origin` 指向新 repo。更新流程：

```sh
./export.sh
git add git-workshop.ipynb index.html workshop.css workshop.js README.md
git commit -m "Update workshop slides"
git push
```

舊 `chennjustin/git-workshop-2026` 遠端 repo 沒有刪除或覆寫。

## 來源與修訂

改編自梁安哲的 [2024 PD Git & GitHub 工作坊](https://github.com/namwoam/sprout-material/tree/main/pd2024-git)。保留原教材部分圖片、圖解及章節架構，未另行授予原素材的新授權。

修訂包括：補上 Git / GitHub 與作者設定；更正 Ubuntu 安裝指令；明確區分暫存與提交；移除固定 commit 的 reset 操作；以實際建立 dev、快轉合併與選做衝突練習取代預建分支；補齊個人 remote 與 GitHub 認證流程。

Reveal.js 使用 MIT 授權，原始授權見 `vendor/reveal/LICENSE`。為離線播放，simple 主題移除了外部字型 import，改用系統字型。
