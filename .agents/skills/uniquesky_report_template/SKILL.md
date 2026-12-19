---
name: uniquesky_report_template
description: 天唯 (Uniquesky) 專屬雙語響應式 HTML 報告模板生成與維護技能。承襲官網視覺、整合手機端折疊與圖表化原則、雙語自動切換、PDF 列印及通用 DOM-to-MD 下載引擎。當提到「天唯報告」、「Uniquesky」、「天唯模板」時觸發。嚴禁用於修改舊版 Foxlink 歸檔報告或歷史 reports/ 目錄。
---

# Uniquesky Report Template (天唯專屬報告模板技能)

> [!IMPORTANT]
> **【核心職責與一票否決硬鎖】**
> - 本技能為 `htmal-report` 專案專屬技能，負責維護天唯 (Uniquesky) 品牌視覺報告模板與元件規範。
> - **職責分離**：本技能負責「生成與驗證天唯報告 HTML」，雲端發布與連結生成請一律調用 [html_report_publisher](../html_report_publisher/SKILL.md)。
> - 🔴 **一票否決**：
>   1. 嚴禁破壞頂部固定殼層（Logo、動態導航、`[繁體中文 | English]` 雙語切換、`下載 MD`、`輸出 PDF` 按鈕）。
>   2. 嚴禁在手機端堆砌純文字牆！長篇細節必須收合於 `<details>` 折疊面板，量化數據必須優先圖表化或使用 KPI 卡片。
>   3. 嚴禁用於修改舊版 Foxlink 報告或歷史 `reports/` 檔案。

---

## 📱 生成報告五大核心原則 (AI 必守鐵律)

AI 可依據實際報告場景（合作提案、技術對接書、專案週報、BOM 評估等）自由規劃章節結構，但必須遵守以下固定規範：

1. **固定殼層與官網視覺**：
   - 使用純白 Sticky 導航列 + 天唯官方 Logo（`https://unique-sky.com.tw/wp-content/uploads/2026/05/us-svg-opt1.png`）+ 深海午夜藍 Hero 橫幅（`#061427` → `#031d3a` → `#06264c`）+ 淺灰白底圓角卡片內文。
2. **手機優先＋該折疊就折疊**：
   - 嚴禁大段純文字堆砌！超過 3 行的補充說明、規格定義、附錄或風險明細，強制置入 `.us-accordion > details` 折疊面板。
3. **該圖表就圖表**：
   - 數據佔比、進度、趨勢與成本對比，優先使用 `Chart.js` 圖表或 `.us-kpi-grid` 指標卡呈現；並為 `<canvas>` 加上 `data-md-summary-zh` / `data-md-summary-en` 屬性，確保匯出 MD 不遺失數據。
4. **雙語自動偵測 ＋ 手動切換**：
   - 每個內容節點皆須成對提供 `data-lang="zh"` 與 `data-lang="en"`；頁首自動讀取 `navigator.language` 切換語系，並可點擊 `[繁體中文 | English]` 即時切換與觸發 `window.onUniqueskyLangChange(lang)` 更新圖表。
5. **雙格式匯出（對齊 Foxlink PDF + 通用 MD 引擎）**：
   - **輸出 PDF**：對齊 Foxlink 原生 `window.print()` ＋ `@media print`，列印前自動展開所有 `<details>` 折疊項。
   - **下載 MD**：透過內建通用 DOM-to-Markdown 萃取引擎，自動按當前語言解析標題、KPI、列表、表格、折疊面板與圖表摘要，可直接複用於任何報告場景。
6. **標配浮動 AI 問答助手（Teaforia LLM + SenseVoice 中文語音/文字）**：
   - 所有報告一律標配右下角可縮放（氣泡／小窗／放大）浮動 AI 問答助手，自動讀取當前報告繁中 Markdown 作為知識庫（`qwen3.5-9b` 串流＋安全 Markdown 渲染、`sensevoice` 中文語音輸入、離線狀態自動偵測警示、列印/匯出自動隱藏）。

---

## 🚀 高頻場景與指令導航 (CLI)

| 常用場景 | 推薦指令 (具備固定簽名) |
| :--- | :--- |
| **查看可用模板清單** | `py .agents\skills\uniquesky_report_template\scripts\uniquesky_report_template.py list-templates` |
| **從模板初始化新報告** | `py .agents\skills\uniquesky_report_template\scripts\uniquesky_report_template.py init --output "report.html"` |
| **驗證報告合規性** | `py .agents\skills\uniquesky_report_template\scripts\uniquesky_report_template.py validate --file "report.html"` |
| **狀態與模板健檢** | `py .agents\skills\uniquesky_report_template\scripts\uniquesky_report_template.py status` |

---

## 🧭 深入指南與模板索引 (按需讀取)

| 任務情境 | 查閱檔案 |
| :--- | :--- |
| 基礎自適應萬用模板 (所有場景之母版) | [templates/base_adaptive_report.html](templates/base_adaptive_report.html) |
| HTML 元件寫法、圖表雙語掛鉤與 MD 萃取標記規範 | [references/design_and_authoring_guide.md](references/design_and_authoring_guide.md) |
| CLI 全量子命令與參數手冊 | [references/cli_manual.md](references/cli_manual.md) |
