#!/usr/bin/env python3
"""更新タグ検査の単体テスト。pytest は使わず、終了コード 0/1 で返す。"""

from __future__ import annotations

import importlib.util
import io
import json
import sys
import tempfile
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
CHECKER_PATH = HERE / "check-update-tags.py"
EM_DASH = "\u2014"
FULLWIDTH_ONE = "\uff11"

TAGS = [
    "廃止",
    "破壊的変更",
    "セキュリティ",
    "料金",
    "新機能",
    "仕様",
    "予定",
    "動向",
    "版更新",
    "据え置き",
    "観測",
]

GOOD_DIGEST = """\
## 今日のハイライト

### 1. [新機能] タイトル — 含意
### 2. [料金+新機能] もう一つ — 含意

## 本文

- [破壊的変更+新機能] 見出し
- [版更新] 見出し
- [据え置き] 見出し
- [観測] 見出し
  - 子行の [未知] は見ない
- （ハイライト1参照）
- （ハイライト参照）
- （ハイライト１参照）
- https://example.com/only
- 直近の期限は明日

## 注目スケジュール

- タグなしの予定

## 採録を見送った案件

- 見送った

## 改善メモ

- メモ
"""

BAD_DIGEST = """\
## 今日のハイライト

### 1. [新機能+破壊的変更] 逆順 — 含意
### 1. [新機能] ハイフン - 含意

## 本文
- タグなし
- [未知] 見出し
- [廃止+新機能+料金] 三つ
- https://example.com 注記
"""

BAD_DIGEST_ERRORS = [
    "3: [新機能+破壊的変更] 副は主より優先順が下",
    "4: ハイライトは「### N. [タグ] タイトル — 含意」",
    "7: 項目の行頭に [タグ] が無い",
    "8: [未知] 11語以外",
    "9: [廃止+新機能+料金] 主は1語、副は1語まで",
    "10: 項目の行頭に [タグ] が無い",
]

DAILY = """\
## 今日のハイライト
### 1. [新機能] タイトル — 含意

## その他
- タグなしの箇条書き

## カテゴリ別まとめ
- [料金+破壊的変更] **見出し** — 本文
- （ハイライト1参照）
- https://example.com/only
- 直近の期限は明日

- [新機能] 太字が無い — 本文
"""

DIGEST_PATH = "digests/2026/12/ai-news-2026-12-03.md"
RENAMED_PATH = "digests/2026/12/ai-news-2026-12-04.md"


def load_checker():
    spec = importlib.util.spec_from_file_location("check_update_tags", CHECKER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"読み込めない: {CHECKER_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def expect(actual, expected, label):
    if actual != expected:
        raise AssertionError(f"{label}\n実際: {actual!r}\n期待: {expected!r}")


def invoke_hook(module, raw, git_return=None):
    stdout = io.StringIO()
    stderr = io.StringIO()
    with redirect_stdout(stdout), redirect_stderr(stderr):
        with patch.object(sys, "stdin", io.StringIO(raw)):
            if git_return is None:
                code = module.run_hook()
            else:
                with patch.object(module, "git_lines", return_value=git_return):
                    code = module.run_hook()
    return code, stdout.getvalue(), stderr.getvalue()


def case_eleven_tags(module):
    expect(module.ORDER, TAGS, "11語")
    for tag in TAGS:
        expect(module.tag_error(tag), None, tag)


def case_allowed_pairs(module):
    for token in ("料金+破壊的変更", "破壊的変更+新機能", "料金+新機能"):
        expect(module.tag_error(token), None, token)


def case_priority(module):
    for token in ("新機能+破壊的変更", "新機能+新機能"):
        expect(module.tag_error(token), "副は主より優先順が下", token)


def case_shape(module):
    expect(module.tag_error("廃止+新機能+料金"), "主は1語、副は1語まで", "3語")
    expect(module.tag_error("未知"), "11語以外", "未知")
    expect(module.tag_error("新機能+"), "11語以外", "空の副")


def case_good_digest(module):
    if EM_DASH not in GOOD_DIGEST or FULLWIDTH_ONE not in GOOD_DIGEST:
        raise AssertionError("em dash または全角１がフィクスチャから消えている")
    expect(GOOD_DIGEST.splitlines()[2], "### 1. [新機能] タイトル — 含意", "ハイライト1")
    expect(GOOD_DIGEST.splitlines()[3], "### 2. [料金+新機能] もう一つ — 含意", "ハイライト2")
    expect(module.check_text(GOOD_DIGEST, "digest"), [], "正規ダイジェスト")


def case_bad_digest(module):
    if " - " not in BAD_DIGEST.splitlines()[3] or EM_DASH in BAD_DIGEST.splitlines()[3]:
        raise AssertionError("4行目は ASCII ハイフンである")
    expect(module.check_text(BAD_DIGEST, "digest"), BAD_DIGEST_ERRORS, "壊れたダイジェスト")


def case_daily(module):
    expect(
        module.check_text(DAILY, "daily"),
        ["13: カテゴリ行は「- [タグ] **見出し** — 本文」"],
        "日次",
    )


def case_files(module):
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        before = root / "ai-news-2026-09-23.md"
        before.write_text("## 本文\n- タグなし\n", encoding="utf-8")
        expect(module.check_file(before), [], "2026-09-23")

        started = root / "ai-news-2026-09-24.md"
        started.write_text("## 本文\n- タグなし\n", encoding="utf-8")
        expect(module.check_file(started), ["2: 項目の行頭に [タグ] が無い"], "2026-09-24")

        daily_name = Path("ai-news-daily-2026-12-03.md")
        expect(module.kind_of(daily_name), "daily", "日次の種別")
        daily = root / daily_name.name
        daily.write_text(
            "## 今日のハイライト\n### 1. [新機能] タイトル — 含意\n",
            encoding="utf-8",
        )
        expect(module.check_file(daily), [], "正規の日次ハイライト")

        missing = root / "ai-news-2026-12-03-missing.md"
        expect(module.check_file(missing), [f"ファイルが無い: {missing}"], "欠落")

    expect(module.is_news_file(Path("README.md")), False, "README")
    expect(module.is_news_file(Path("ai-news-2026-12-03.md")), True, "ダイジェスト名")


def case_hook_commit(module):
    with patch.object(module, "git_lines", return_value=[DIGEST_PATH, "README.md"]) as mocked:
        result = module.hook_targets("git commit -m test")
    expect(mocked.call_args.args[0], ["diff", "--cached", "--name-only"], "commit の git")
    expect(result, [Path(DIGEST_PATH)], "commit の対象")


def case_hook_push(module):
    with patch.object(
        module,
        "git_lines",
        side_effect=[[], [DIGEST_PATH, "index.html"]],
    ) as mocked:
        result = module.hook_targets("git push origin HEAD:main")
    expect(
        [call.args[0] for call in mocked.call_args_list],
        [
            ["diff", "--name-only", "origin/main...HEAD"],
            ["diff", "--name-only", "HEAD~1", "HEAD"],
        ],
        "push の git",
    )
    expect(result, [Path(DIGEST_PATH)], "push の対象")


def case_hook_all(module):
    porcelain = [
        "M  digests/2026/12/ai-news-2026-12-03.md",
        "R  old.md -> digests/2026/12/ai-news-2026-12-04.md",
        "M  README.md",
    ]
    with patch.object(module, "git_lines", return_value=porcelain) as mocked:
        result = module.hook_targets("git commit --all")
    expect(mocked.call_args.args[0], ["status", "--porcelain"], "commit --all の git")
    expect(result, [Path(DIGEST_PATH), Path(RENAMED_PATH)], "commit --all の対象")


def case_ci_targets(module):
    with patch.object(module, "git_lines", return_value=[]) as mocked:
        module.ci_targets("0" * 40)
    expect(
        mocked.call_args.args[0],
        ["diff", "--name-only", "HEAD~1", "HEAD"],
        "全ゼロの since",
    )
    with patch.object(module, "git_lines", return_value=[]) as mocked:
        module.ci_targets("abc123")
    expect(
        mocked.call_args.args[0],
        ["diff", "--name-only", "abc123", "HEAD"],
        "SHA の since",
    )


def case_run_hook(module):
    code, stdout, _stderr = invoke_hook(module, "")
    expect(code, 0, "空の標準入力")
    expect(stdout, "", "空の標準入力の stdout")

    code, stdout, _stderr = invoke_hook(module, "not-json")
    expect(code, 0, "JSON ではない")
    expect(stdout, "", "JSON ではないときの stdout")

    code, stdout, _stderr = invoke_hook(module, json.dumps({"tool_input": {"cmd": "ls"}}))
    expect(code, 0, "ls")
    expect(stdout, "", "ls の stdout")

    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        good = root / "ai-news-2026-12-03.md"
        good.write_text(GOOD_DIGEST, encoding="utf-8")
        code, stdout, stderr = invoke_hook(
            module,
            json.dumps({"tool_input": {"cmd": "git commit -m test"}}),
            git_return=[str(good)],
        )
        expect(code, 0, "合格ファイル")
        expect(stdout, "", "合格ファイルの stdout")
        if "合格" not in stderr:
            raise AssertionError(f"stderr に合格が無い: {stderr!r}")

        bad = root / "ai-news-2026-12-04.md"
        bad.write_text(BAD_DIGEST, encoding="utf-8")
        code, stdout, stderr = invoke_hook(
            module,
            json.dumps({"tool_input": {"cmd": "git commit -m test"}}),
            git_return=[str(bad)],
        )
        expect(code, 2, "不合格ファイル")
        expect(stdout, "", "不合格ファイルの stdout")
        if "不一致のままコミット・push しない" not in stderr:
            raise AssertionError(f"stderr が違う: {stderr!r}")


def case_main_codes(module):
    with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
        expect(module.main([]), 1, "引数なし")

    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        before = root / "ai-news-2026-09-23.md"
        before.write_text(BAD_DIGEST, encoding="utf-8")
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            expect(module.main([str(before)]), 0, "適用開始前")

        bad = root / "ai-news-2026-12-03.md"
        bad.write_text(BAD_DIGEST, encoding="utf-8")
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            expect(module.main([str(bad)]), 1, "不合格ファイル")


CASES = [
    ("11語はどれもタグエラーにならない", case_eleven_tags),
    ("料金+破壊的変更と下位の副は通る", case_allowed_pairs),
    ("逆順と同一語の副は優先順が下", case_priority),
    ("3語・未知・空の副を拒む", case_shape),
    ("ダイジェストの正規行と対象外行は合格する", case_good_digest),
    ("壊れたダイジェストは行ごとに止まる", case_bad_digest),
    ("日次は太字の無いカテゴリ行だけを返す", case_daily),
    ("適用開始日とファイル種別を分ける", case_files),
    ("コミットの対象はダイジェストだけ残す", case_hook_commit),
    ("push は空差分のあとダイジェストだけ残す", case_hook_push),
    ("commit --all は改名先のダイジェストを見る", case_hook_all),
    ("全ゼロの since は HEAD~1、SHA はそのまま使う", case_ci_targets),
    ("フックの標準出力は空で終了コードが分かれる", case_run_hook),
    ("引数なしは1、適用開始前は0、不合格ファイルは1", case_main_codes),
]


def main() -> int:
    module = load_checker()
    failed = False
    for name, fn in CASES:
        try:
            fn(module)
        except Exception as exc:
            failed = True
            print(f"不合格: {name}: {exc}", file=sys.stderr)
        else:
            print(f"合格: {name}")
    if failed:
        print("不合格", file=sys.stderr)
        return 1
    print("合格")
    return 0


if __name__ == "__main__":
    sys.exit(main())
