---
name: foxlink_report_template
description: 正崴 (Foxlink) 專屬雙語響應式 HTML 報告模板生成與維護技能。承襲既有 Foxlink 暗色科技風官方配色，新增亮/暗雙模式切換、內嵌 RAW_MD 知識庫（0ms 導出 MD 與 AI 助手同源）、PDF 列印，以及中英連動浮動 AI 問答助手（中文 SenseVoice / 英文 Whisper-1 雙軌語音）。當提到「Foxlink 報告」、「正崴報告」、「foxlink 模板」、「foxlink_report_template」時觸發。嚴禁用於修改舊版歸檔報告或歷史 reports/ 目錄。
---

# Foxlink Report Template (正崴專屬報告模板技能)

> [!IMPORTANT]
> **【核心職責與一票否決硬鎖】**
> - 本技能為 `htmal-report` 專案專屬技能，負責維護正崴 (Foxlink) 品牌視覺報告模板與元件規範。
> - **職責分離**：本技能負責「生成與驗證 Foxlink 報告 HTML」，雲端發布與連結生成請一律調用 [html_report_publisher](../html_report_publisher/SKILL.md)。
> - 🔴 **一票否決**：
>   1. 嚴禁破壞頂部固定殼層（Foxlink Logo、`亮/暗模式`、`Export PDF`、`Export MD`、`[中文 | English]` 雙語切換）。
>   2. 嚴禁修改既有 `reports/` 歷史歸檔報告。
>   3. 報告內必須保留 `RAW_MD_ZH` / `RAW_MD_EN`（與「導出 MD」及 AI 助手知識庫 100% 同源，免額外 R2 外掛依賴）。

---

## 核心規範

1. **官方視覺 ＋ 亮/暗雙模式 (`data-theme="dark" | "light"`)**：
   - 預設沿用 `vzwhtdn` 正規 Foxlink 暗色系（`#111827` 底、`#1f2937` 卡片、`#3b82f6` / `#60a5fa` 科技藍），並支援一鍵切換亮模式（`#f1f5f9` 底、`#ffffff` 卡片、`#2563eb` 企業藍），狀態記憶於 `localStorage`。
2. **內嵌 Markdown 知識庫 (Single Source of Truth)**：
   - 報告 HTML 內建 `RAW_MD_ZH` 與 `RAW_MD_EN` 常數，同時供應「導出 MD」按鈕與右下角 AI 問答助手；若某份報告未填 `RAW_MD_*`，自動降級為 DOM-to-MD 萃取引擎備援。
3. **中英連動浮動 AI 問答助手 (Teaforia LLM + SenseVoice / Whisper-1)**：
   - 切換語系時同步更新：AI 助手介面文案、快捷提問 Chips、`systemPrompt`、知識庫語言（`RAW_MD_ZH` / `RAW_MD_EN`）。
   - 語音辨識自動切換：**繁體中文模式 → `sensevoice`**、**英文模式 → `whisper-1`**。
   - 列印 PDF 與匯出時自動隱藏（`no-print`）。
4. **手機優先與 PDF 友善**：
   - 表格外層統一包覆 `.table-wrapper`（支援手機橫向滑動），長篇明細建議使用 `<details>` 折疊面板；列印 PDF 時自動切回白底黑字並展開折疊項。

---

## CLI 指令速查

| 場景 | 指令 |
| :--- | :--- |
| **查看可用模板** | `py .agents\skills\foxlink_report_template\scripts\foxlink_report_template.py list-templates` |
| **初始化新報告** | `py .agents\skills\foxlink_report_template\scripts\foxlink_report_template.py init --output "drafts/my_report.html"` |
| **驗證報告合規** | `py .agents\skills\foxlink_report_template\scripts\foxlink_report_template.py validate --file "drafts/my_report.html"` |
| **技能狀態健檢** | `py .agents\skills\foxlink_report_template\scripts\foxlink_report_template.py status` |

---

## 參考索引

| 任務情境 | 檔案 |
| :--- | :--- |
| Foxlink 萬用雙語亮暗模板母版 | [templates/base_foxlink_report.html](templates/base_foxlink_report.html) |
| 元件寫法、雙語掛鉤與 AI 助手規範 | [references/design_and_authoring_guide.md](references/design_and_authoring_guide.md) |
