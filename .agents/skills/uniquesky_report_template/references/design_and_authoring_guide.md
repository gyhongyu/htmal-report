# 🎨 天唯報告設計規範與跨場景元件指南

> 本指南協助 AI 代理人在任何商業或技術報告場景中，正確複用 `templates/base_adaptive_report.html` 的元件與通用 MD 萃取標記。

---

## 一、 官網萃取色票 (Uniquesky Design Tokens)

| 角色 | CSS 變數 | 色碼 | 用途說明 |
| :--- | :--- | :--- | :--- |
| **深海午夜藍** | `--us-navy-deep` / `--us-navy-mid` | `#061427` / `#031d3a` | Hero 封面漸層背景、表格表頭、頁尾 |
| **品牌主藍** | `--us-blue-brand` / `--us-blue-accent` | `#003c96` / `#005ea8` | 語言切換選中態、Icon Badge 圖標、圖表主色 |
| **科技青綠** | `--us-teal` / `--us-teal-dark` | `#00a896` / `#037f9a` | 主強調按鈕、KPI 頂邊條、Callout 邊線 |
| **品牌點綴橘** | `--us-orange` | `#f97316` | 待辦警告 KPI 邊條、圖表輔助對比色 |
| **頁面淺灰底** | `--us-bg-page` | `#f8fafc` | 主體背景（提升手機閱讀與 PDF 輸出對比度） |

---

## 二、 通用 DOM-to-Markdown 萃取規則 (跨場景複用關鍵)

內建的 `exportMarkdown()` 引擎會掃描 `<div id="report-root">` 並依語意轉換。為確保任何新報告都能完美匯出 MD，請遵守：

1. **雙語成對標記**：
   - 使用 `data-lang="zh"` 與 `data-lang="en"` 成對標記。引擎會自動過濾掉非當前語系的節點。
2. **動態導航自動生成**：
   - 每個主要章節使用 `<section id="sec-xxx" class="us-section" data-nav-zh="中文短標題" data-nav-en="English Short">`；頂部桌面導航與手機膠囊導航會自動生成，不需手動編寫 `<nav>`。
3. **圖表數據不遺失**：
   - 每個 `<canvas>` 標籤必須加上 `data-md-summary-zh="..."` 與 `data-md-summary-en="..."`，匯出 MD 時引擎會將該摘要轉為 `> **[Chart]** ...` 引用塊。
   - 若圖表內含 Chart.js 實例，請實作全域回呼 `window.onUniqueskyLangChange = function(lang) { ... }` 同步切換圖表軸線與圖例語言。
4. **純裝飾或互動控制元件標記排除**：
   - 不希望出現在 MD 裡的按鈕或提示橫幅，請加上 `no-export` class（例如 `.us-hero-cta.no-export`、`.us-accordion-toolbar.no-export`）。
5. **折疊面板無障礙與 MD 兼容**：
   - 依據 Modern Web Guidance 規範，`<summary>` 內**嚴禁放置 `<h2>`/`<h3>`**，請直接包在 `<span>` 內。
   - 即使頁面上的 `<details>` 處於收合狀態，匯出 MD 與列印 PDF 時都會自動展開並完整包含其內部內容。

---

## 三、 未來擴充更多專屬模板

若後續需要針對特定場景（如 `cooperation_proposal.html` 合作提案、或 `weekly_sync.html` 專案週報）建立專用骨架：
1. 複製 `templates/base_adaptive_report.html` 作為起點（保留完整 `<header>`、CSS 變數、雙語切換與 MD/PDF 腳本）。
2. 在 `<main id="report-content">` 內替換為該場景專屬的固定章節骨架。
3. 存入 `templates/` 目錄即可透過 `uniquesky_report_template.py list-templates` 與 `init --template <檔名>` 直接調用。
