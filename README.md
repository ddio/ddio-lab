# ddio lab

ddio 的實驗與初探，放在 <https://lab.ddio.io/>。每個專案一個資料夾，全部是靜態網頁。

## 專案

| 路徑 | 內容 |
|---|---|
| [`/fb-rental-first-look/`](https://lab.ddio.io/fb-rental-first-look/) | 誰在用臉書招租？臉書租屋資料初探 |

## 結構

```
projects/<專案代稱>/   原始資料與產生腳本；pages.json 列出每一頁的標題與分享圖文
site/                  部署出去的靜態檔（site/<專案代稱>/<頁>/index.html）
tools/                 分享圖、首頁、規則檢查
build.sh               重建整個站
```

## 規則

1. **每一頁都要有社群分享圖文。** `site/` 底下每個 `index.html` 都要有 `og:title`、`og:description`、`og:image`、`og:url` 和 `twitter:card`（`summary_large_image`），而且每頁有自己的 1200×630 分享圖 `og.png`、自己的標題和一句話摘要，不共用。`tools/check_social.py` 會檢查，不合格不部署。
   - **分享圖優先用該頁的視覺化圖表。** 在 `pages.json` 用 `og_figure` 指定頁面上的圖表，標題要和那張圖講同一件事；沒有圖表的頁才用大數字版（`og_stat`）。
2. **每一頁有自己的網址。** 報告分成幾篇就有幾個路徑，不用 `#` 切換。
3. **只放靜態檔。** 新增專案不需要動 DNS 或伺服器設定。
4. 專案代稱用英文小寫加連字號。
5. **每一頁都有 GoatCounter 流量統計**（`ddio-lab.goatcounter.com`）。`tools/analytics.py` 在建站時自動加上，不用手寫；同一支檢查腳本會確認。

## 新增專案

1. 建 `projects/<代稱>/`，放 `pages.json`（第一筆是專案首頁）和產生 `site/<代稱>/` 的 `build.sh`。
2. `./build.sh` 重建並檢查。
3. commit 後推上 `main`，GitHub Actions 會先檢查分享規則，再部署到 Cloudflare（`.github/workflows/deploy.yml`）。

`site/` 是在本機產生後一併 commit 的，CI 不重建，只檢查和部署。本機重建需要 Python 3 和 Chrome（產生分享圖用）。

部署用的 `CLOUDFLARE_API_TOKEN`、`CLOUDFLARE_ACCOUNT_ID` 放在倉庫的 Actions secrets。

## 授權

- 程式（建置與檢查腳本、圖表程式、skill、CI 設定）：[MIT](LICENSE-MIT)
- 內容（報告文字、圖表、分享圖、彙總數字、說明文件）：[CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0)

引用的資料集各自依原授權。
