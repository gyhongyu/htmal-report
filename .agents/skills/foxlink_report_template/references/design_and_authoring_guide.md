# Foxlink Report Template 設計與撰寫指南

## 1. 主題配色變數 (`data-theme="dark" | "light"`)
- 預設為暗色 (`dark`)，承襲 `vzwhtdn` 官方配色；點擊頂部「亮/暗模式」切換為亮色 (`light`) 並自動儲存於 `localStorage` (`fx_report_theme`)。
- CSS 變數：`--fx-bg-body`, `--fx-bg-card`, `--fx-bg-elevated`, `--fx-border`, `--fx-text`, `--fx-text-muted`, `--fx-accent`, `--fx-h2`, `--fx-h3`, `--fx-th-bg`, `--fx-row-odd`, `--fx-row-even`, `--fx-row-hover`。

## 2. 內嵌 Markdown 知識庫 (`RAW_MD_ZH` / `RAW_MD_EN`)
- 以 JS 字串常數嵌入 `<script>` 區塊（使用 JSON 安全序列化，避免 `</script>` 斷裂）。
- 同時供給頂部 **Export MD** 按鈕與右下角 **AI 問答助手**。
- 若未填入 `RAW_MD_*`，AI 助手自動降級呼叫 `extractFoxlinkReportMd(lang)` 從 DOM 萃取內容。

## 3. 浮動 AI 問答助手連動
- 端點：`https://llm.teaforia.in/v1`（TeaforiaClient ES Module）。
- 模型：`qwen3.5-9b`（對話串流）。
- 語音辨識：
  - `lang === 'zh'` → `sensevoice`
  - `lang === 'en'` → `whisper-1`
- 每次呼叫 `window.updateLanguage(lang)` 時，自動同步切換 AI 助手介面文字、快捷問題 Chips、placeholder 與 `systemPrompt`。
