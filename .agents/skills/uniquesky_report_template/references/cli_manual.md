# 📖 uniquesky_report_template CLI 參數與子命令手冊

> **導航指引**：日常執行可隨時加上 `--help` 查看最新參數定義。

---

## 一、 子命令總覽

### 1. `list-templates` (列出可用模板)
```powershell
py .agents\skills\uniquesky_report_template\scripts\uniquesky_report_template.py list-templates
```
- 列出 `templates/` 目錄中所有 `.html` 模板與檔案大小。

### 2. `init` (從指定模板初始化報告檔案)
```powershell
py .agents\skills\uniquesky_report_template\scripts\uniquesky_report_template.py init --output "drafts/my_report.html" [--template base_adaptive_report.html] [--force]
```
- `--output, -o`：輸出的 HTML 檔案路徑（必填）。
- `--template, -t`：選用的模板檔名（預設 `base_adaptive_report.html`）。
- `--force, -f`：若目標檔案已存在則覆蓋。

### 3. `validate` (驗證報告合規性)
```powershell
py .agents\skills\uniquesky_report_template\scripts\uniquesky_report_template.py validate --file "drafts/my_report.html"
```
- 檢查項目：
  1. 天唯 Logo 與深藍視覺變數存在。
  2. 具備雙語自動切換（`data-lang="zh"` 與 `data-lang="en"`）與語言控制按鈕。
  3. 具備 PDF 列印鈕 (`export-pdf-btn`) 與 MD 下載鈕 (`export-md-btn`)。
  4. 具備手機端防文字牆結構（`<details>` 折疊面板與 `.table-wrapper` 響應式容器）。

### 4. `status` (技能與模板狀態自檢)
```powershell
py .agents\skills\uniquesky_report_template\scripts\uniquesky_report_template.py status [--json]
```
