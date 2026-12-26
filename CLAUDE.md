# CLAUDE.md

ddio lab：放在 lab.ddio.io 的靜態網頁倉庫，一個專案一個資料夾。說明見 README.md。

## 必守規則

- **每一頁都要有社群分享圖文**：新增或修改頁面時，同步更新該專案 `pages.json` 的 `title`、`description` 和分享圖用的 `og_*` 欄位，每頁各自一份、不共用。分享圖優先用該頁的視覺化圖表（`og_figure`），標題和圖要講同一件事，產生後要實際看過圖；沒有圖表的頁才用大數字版。改完跑 `./build.sh`，`tools/check_social.py` 不通過就不部署。
- 每一頁都要有 GoatCounter 流量統計；`./build.sh` 會自動加上（`tools/analytics.py`），不要手寫進各專案的頁面。
- 每一頁有自己的路徑（`site/<專案>/<頁>/index.html`），不用 `#` 分頁。
- 內文以繁體中文為主，白話、先講發現再講方法，不寫分析過程的自述；樣式走報導式（細線、直角），不要圓角加粗框，不做 dark mode。
- `site/` 是產生物，但要一併 commit；改內容請改 `projects/` 底下的來源再重建。
- 推上 `main` 就會由 GitHub Actions 自動部署上線，所以推送本身是對外動作，先確認。
- 授權 CC BY-SA 4.0，頁尾要標示。
