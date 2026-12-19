#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
foxlink_report_template.py - 正崴 (Foxlink) 專屬雙語響應式 HTML 報告模板管理與驗證 CLI
"""

import sys
import json
import shutil
import argparse
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = SKILL_DIR / "templates"


def cmd_list_templates(args):
    if not TEMPLATES_DIR.exists():
        print("❌ templates 目錄不存在。")
        return 1
    files = sorted(TEMPLATES_DIR.glob("*.html"))
    if args.json:
        print(json.dumps([{"name": f.name, "bytes": f.stat().st_size} for f in files], ensure_ascii=False, indent=2))
        return 0
    print(f"📂 可用 Foxlink 模板 ({len(files)} 份):")
    for f in files:
        print(f"  - {f.name} ({f.stat().st_size:,} bytes)")
    return 0


def cmd_init(args):
    tpl = TEMPLATES_DIR / args.template
    if not tpl.exists():
        sys.stderr.write(f"❌ 找不到模板: {tpl}\n")
        return 1
    out = Path(args.output)
    if out.exists() and not args.force:
        sys.stderr.write(f"❌ 目標檔案已存在 (請加 --force 覆蓋): {out}\n")
        return 1
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(tpl, out)
    print(f"✅ 已從 [{tpl.name}] 初始化 Foxlink 報告模板至: {out.resolve()}")
    return 0


def cmd_validate(args):
    target = Path(args.file)
    if not target.exists():
        sys.stderr.write(f"❌ 找不到目標檔案: {target}\n")
        return 1
    html = target.read_text(encoding="utf-8", errors="replace")

    checks = [
        ("Foxlink 品牌識別", "foxlink.com" in html or "Foxlink" in html),
        ("繁體中文標記 (data-lang=\"zh\")", 'data-lang="zh"' in html),
        ("英文標記 (data-lang=\"en\")", 'data-lang="en"' in html),
        ("亮/暗雙模式切換 (data-theme & theme-toggle)", 'theme-toggle' in html and 'data-theme' in html),
        ("PDF 列印輸出功能 (export-pdf-btn)", "export-pdf-btn" in html and "window.print()" in html),
        ("MD 導出與內嵌知識庫 (RAW_MD_ZH/EN)", "export-md-btn" in html and "RAW_MD_ZH" in html and "RAW_MD_EN" in html),
        ("響應式表格容器 (.table-wrapper)", "table-wrapper" in html),
        ("浮動 AI 問答助手 (.fx-ai-panel)", "fx-ai-panel" in html and "renderSafeMarkdown" in html),
        ("雙軌語音辨識 (sensevoice + whisper-1)", "sensevoice" in html and "whisper-1" in html),
    ]

    failed = []
    print(f"🔍 正在驗證 Foxlink 報告合規性: {target}")
    for label, ok in checks:
        icon = "✅" if ok else "❌"
        print(f"  {icon} {label}")
        if not ok:
            failed.append(label)

    if failed:
        print(f"⚠️ 驗證未完全通過，缺少 {len(failed)} 項規範。")
        return 1
    print("🎉 驗證通過！完全符合 Foxlink 報告模板規範。")
    return 0


def cmd_status(args):
    templates = sorted(f.name for f in TEMPLATES_DIR.glob("*.html")) if TEMPLATES_DIR.exists() else []
    payload = {
        "skill": "foxlink_report_template",
        "skill_dir": str(SKILL_DIR),
        "templates": templates,
        "ready": len(templates) > 0,
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"✅ [foxlink_report_template] 就緒！目前收錄 {len(templates)} 份模板: {', '.join(templates)}")
    return 0


def main():
    parser = argparse.ArgumentParser(description="正崴 (Foxlink) 專屬雙語響應式 HTML 報告模板管理 CLI")
    subparsers = parser.add_subparsers(dest="command", help="子命令")

    p_list = subparsers.add_parser("list-templates", help="列出所有可用模板")
    p_list.add_argument("--json", action="store_true", help="JSON 格式輸出")

    p_init = subparsers.add_parser("init", help="從模板初始化報告 HTML")
    p_init.add_argument("--output", "-o", required=True, help="輸出檔案路徑")
    p_init.add_argument("--template", "-t", default="base_foxlink_report.html", help="模板檔名")
    p_init.add_argument("--force", "-f", action="store_true", help="覆蓋已存在檔案")

    p_val = subparsers.add_parser("validate", help="驗證報告是否符合 Foxlink 規範")
    p_val.add_argument("--file", "-f", required=True, help="欲驗證的 HTML 檔案")

    p_status = subparsers.add_parser("status", help="檢查技能與模板狀態")
    p_status.add_argument("--json", action="store_true", help="JSON 格式輸出")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return 0

    handlers = {
        "list-templates": cmd_list_templates,
        "init": cmd_init,
        "validate": cmd_validate,
        "status": cmd_status,
    }
    return handlers[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
