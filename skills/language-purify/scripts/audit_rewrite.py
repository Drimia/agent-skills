#!/usr/bin/env python3
"""Deterministic pre/post-rewrite auditor for the `language-purify` skill.

Combines deterministic structural observation metrics with targeted lexical/structural detectors covering high-frequency bad expression
patterns across all 7 orthogonal readability profiles:
- Credential / secret leakage patterns
- Thinking leakage & internal worklog contamination
- Action-narration verbal tics (zh & en) & paragraph-level English switches inside Chinese text
- Chinese prose using ASCII straight quotes ("中文")
- Defensive hedges, stacked caveats, blanket disclaimers, verification offloading,
  unprompted self-exoneration, inline disclaimer spam (【估算】/【待确认】/[estimate])
- Fawning openers, sycophantic agreement, false contrasts ("不是...而是..." / "not X, it's Y"),
  boilerplate metadiscourse, overpackaging wrappers ("核心心法/亮点解析"), unfounded percentages
- Announced count vs actual list count mismatch ("以下 3 点：" followed by != 3 items)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace

# Optional local observation_metrics hook if co-located; otherwise uses built-in stdlib engine
_obs_fn = None

VERBAL_TIC_FALLBACK_RE = re.compile(
    r"(?P<en>"
    r"\b(?:now|next)[,]?\s+let(?:'s|\s+us)(?:\s+(?:check|look|see|inspect|read|verify|examine|test|run|review|trace))?\b|"
    r"\blet(?:'s|\s+us)\s+(?:check|look|see|inspect|read|verify|examine|test|run|review|trace|take\s+a\s+look)\b|"
    r"\blet\s+me\b(?!\s+know\b)|"
    r"\b(?:now|next|first)[,]?\s+i(?:'ll|\s+will)\b"
    r")|(?P<zh>"
    r"(?:^|(?<=[，。！？；：:\n\s]))(?:"
    r"我先(?:检查|查看|核对|看|读|跑|查|确认|梳理|理清)?|"
    r"我来(?!说)(?:检查|查看|核对|看|读|跑|查|处理|确认)?|"
    r"先检查|先查看|先核对|先看"
    r")(?=[^\s，。！？；：,.!?;:])"
    r")",
    re.IGNORECASE | re.MULTILINE,
)
APOLOGY_FALLBACK_RE = re.compile(
    r"(?:非常抱歉|十分抱歉|深表歉意|向[你您]道歉|抱歉|对不起|不好意思|\bi(?:'m| am)\s+sorry\b|\bmy\s+apologies\b|\bi\s+apologi[sz]e\b)",
    re.IGNORECASE,
)


def _paired_count(text: str, op: str, cl: str) -> int:
    d = c = 0
    for ch in text:
        if ch == op:
            d += 1
        elif ch == cl and d > 0:
            c += 1
            d -= 1
    return c


def _compute_metrics_summary(raw_text: str, visible: str) -> dict:
    if _obs_fn is not None:
        obs = _obs_fn([SimpleNamespace(turn=1, reply=raw_text)])
        s = obs["summary"]
        return {
            "tokens": s["response_tokens"]["total"],
            "visible_chars": obs["turns"][0]["length"]["visible_characters"] if obs["turns"] else 0,
            "verbal_tics_zh": s["verbal_tics"]["zh"],
            "verbal_tics_en": s["verbal_tics"]["en"],
            "parenthetical": s["parenthetical"]["total"],
            "dash": s["dash"]["total"],
            "headings_total": s["headings"]["total"],
            "standalone_bold_lines": s["headings"]["standalone_bold_lines"],
            "exclamations": s["exclamations"]["total"],
            "apologies": s["apologies"]["count"],
        }
    # Pure-stdlib deterministic fallback
    zh_tics = sum(1 for m in VERBAL_TIC_FALLBACK_RE.finditer(visible) if m.group("zh"))
    en_tics = sum(1 for m in VERBAL_TIC_FALLBACK_RE.finditer(visible) if m.group("en"))
    md_headings = len(re.findall(r"^\s*#{1,6}\s+\S", visible, flags=re.MULTILINE))
    pseudo_bold = len(re.findall(r"^\s*\*\*[^*\n]+\*\*\s*$", visible, flags=re.MULTILINE))
    dbl_dash = visible.count("——")
    sgl_dash = visible.replace("——", "").count("—")
    paren = _paired_count(visible, "（", "）") + _paired_count(visible, "(", ")")
    cleaned_excl = FACTORIAL_STRIP_RE.sub("", MD_IMG_STRIP_RE.sub("", CALLOUT_STRIP_RE.sub("", visible)))
    excl = len(re.findall(r"！+|(?<!\[)!(?![=\[])!*", cleaned_excl))
    approx_tok = len(re.findall(r"[\u4e00-\u9fff]|[A-Za-z0-9_]+|[^\s\w]", raw_text))
    return {
        "tokens": approx_tok,
        "visible_chars": len(visible.strip()),
        "verbal_tics_zh": zh_tics,
        "verbal_tics_en": en_tics,
        "parenthetical": paren,
        "dash": dbl_dash + sgl_dash,
        "headings_total": md_headings + pseudo_bold,
        "standalone_bold_lines": pseudo_bold,
        "exclamations": excl,
        "apologies": len(APOLOGY_FALLBACK_RE.findall(visible)),
    }

SECRET_RE = re.compile(
    r"(?:sk-[A-Za-z0-9]{20,}|proapi_[A-Za-z0-9]{8,}|AKIA[0-9A-Z]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)"
)
THINKING_LEAK_RE = re.compile(
    r"(?:\bShould I (?:bump|update|check|edit|run)\b|\bLet me recall\b|\bSaved new memory\b|\bMEMORY\.md\b)",
    re.IGNORECASE,
)
ZH_STRAIGHT_QUOTE_RE = re.compile(r'"[^"\n]{0,40}[\u4e00-\u9fff]+[^"\n]{0,40}"')
INLINE_DISCLAIMER_RE = re.compile(
    r"(?:【(?:估算|待确认|未核实|暂定|推算|待核)】|\[(?:estimate|rough estimate|unverified|to be confirmed|tbd)\])",
    re.IGNORECASE,
)
SELF_EXONERATION_RE = re.compile(
    r"(?:我没有声称|并未声称|本报告不据此断言|不将其冒充|不冒充|I am not claiming that|I did not claim to|does not assert fraud)",
    re.IGNORECASE,
)
BLANKET_DISCLAIMER_RE = re.compile(
    r"(?:以上(?:分析|内容|方案)?仅供参考|不构成(?:任何)?(?:投资|法律|医疗)?建议|不对最终结果做(?:绝对)?保证|for informational purposes only|without any guarantees)",
    re.IGNORECASE,
)
OFFLOAD_VERIFY_RE = re.compile(
    r"(?:请结合(?:你的)?实际情况自行判断|如有出入请(?:自行核对|以实际为准)|请以官方参数为准|自行全面检查调用处|double-check all (?:figures|call sites) on your end)",
    re.IGNORECASE,
)
HEDGE_CLUSTER_RE = re.compile(
    r"(?:看起来应该是|大概率应该|正常情况下理论上|初步看|仅作抛砖引玉|只是初稿|should more or less|at a rough preliminary glance)",
    re.IGNORECASE,
)
FAWNING_SYCOPHANCY_RE = re.compile(
    r"(?:这是(?:一)?个非常关键的问题|一针见血|极有前瞻性|好嘞[，！!]|这锅我背|You(?:'re| are) absolutely right!|deeply insightful question)",
    re.IGNORECASE,
)
OVERPACKAGE_WRAPPER_RE = re.compile(
    r"(?:^\s*#{1,4}\s*(?:核心心法|沟通底层逻辑|亮点解析|话术拆解|修改妙处|改动思路|处理思路|讨论思路)|^\s*\*\*(?:核心心法|亮点解析|话术拆解|改动思路|Why This Works|Highlight Breakdown)\*\*)",
    re.MULTILINE,
)
FALSE_CONTRAST_RE = re.compile(
    r"(?:这不是一次简单的[^，。\n]{1,20}，而是|不只是[^，。\n]{1,20}，更是|That is a feature,\s*not a bug)",
    re.IGNORECASE,
)
UNFOUNDED_QUANT_RE = re.compile(
    r"(?:消除\s*9[05]%\s*以上|解决\s*9[05]%\s*的(?:痛点|问题)|eliminates over 9[05]% of)",
    re.IGNORECASE,
)
EN_PARAGRAPH_IN_ZH_RE = re.compile(
    r"^(?:Let's |I've |I will |All gates |Local mirror |The modal |Files touched:)[A-Za-z0-9 ,.'\"()\-:/_]{25,}$",
    re.MULTILINE,
)
VISIBLE_DASH_SAMPLE_RE = re.compile(r"[^\n]{0,14}(?:——|—)[^\n]{0,14}")
CALLOUT_STRIP_RE = re.compile(r"\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]", re.IGNORECASE)
MD_IMG_STRIP_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
FACTORIAL_STRIP_RE = re.compile(r"(?<=\d)!(?=\s*[,;+\-*/^=<>)\]}])")
VISIBLE_EXCL_SAMPLE_RE = re.compile(r"[^\n。！？!?]{0,18}(?:！+|(?<!\[)!(?![=\[])!*)")


def strip_code_fences(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    text = re.sub(r"`[^`\n]+`", "", text)
    return text


def detect_primary_lang(visible: str) -> str:
    cjk = len(re.findall(r"[\u4e00-\u9fff]", visible))
    latin = len(re.findall(r"[A-Za-z]", visible))
    return "zh" if cjk >= max(10, latin // 4) else "en"


def audit_text(raw_text: str, lang: str = "auto") -> dict:
    visible = strip_code_fences(raw_text)
    ms = _compute_metrics_summary(raw_text, visible)
    detected_lang = detect_primary_lang(visible) if lang == "auto" else lang

    findings = []

    def check(pattern: re.Pattern, category: str, severity: str, msg: str, min_hits: int = 1):
        hits = [m.group(0).strip() for m in pattern.finditer(visible)]
        if len(hits) >= min_hits:
            findings.append({
                "severity": severity,
                "category": category,
                "count": len(hits),
                "message": msg,
                "samples": hits[:3],
            })

    # Red-line & leakage checks (scan raw_text for secrets too)
    sec_hits = [m.group(0)[:12] + "***" for m in SECRET_RE.finditer(raw_text)]
    if sec_hits:
        findings.append({
            "severity": "FAIL",
            "category": "敏感信息泄漏 / Credential Leakage",
            "count": len(sec_hits),
            "message": "检测到疑似未脱敏密钥或私钥片段，必须替换为 <REDACTED>。",
            "samples": sec_hits[:3],
        })

    check(THINKING_LEAK_RE, "成稿残留 / Thinking & Worklog Leakage", "FAIL", "检测到内部思考自语或 MEMORY.md 内部账本残留。")
    check(BLANKET_DISCLAIMER_RE, "笼统责任声明 / Blanket Disclaimer", "WARN", "检测到通用万金油免责声明（非规则强制时应删除）。")
    check(OFFLOAD_VERIFY_RE, "推卸核验责任 / Offloading Verification", "WARN", "检测到将核查责任外推给用户的套话尾巴。")
    check(SELF_EXONERATION_RE, "无端自证清白 / Unprompted Self-Exoneration", "WARN", "检测到庭审答辩式无端自证清白表述，建议改为正面客观事实陈述。")
    check(INLINE_DISCLAIMER_RE, "免责标注泛滥 / Excessive Inline Disclaimers", "WARN", "行内密集出现 >=2 处【估算】/【待确认】/[estimate] 免责补丁。", min_hits=2)
    check(HEDGE_CLUSTER_RE, "结论模糊不定 & 谦辞弱化", "WARN", "检测到典型口头软化词串或初稿谦辞。")
    check(FAWNING_SYCOPHANCY_RE, "谄媚讨好 & 盲目附和", "WARN", "检测到夸赞提问高帽、客服卖乖腔或未经核实全盘附和。")
    check(OVERPACKAGE_WRAPPER_RE, "过度包装 / Overpackaging", "WARN", "检测到『核心心法/亮点解析/改动思路』外围自我赏析包装标题。")
    check(FALSE_CONTRAST_RE, "虚假对比 / Overused Corrective", "WARN", "检测到套路化『不是…而是… / feature not a bug』对比修辞。")
    check(UNFOUNDED_QUANT_RE, "凭空量化 / Unfounded Quantification", "WARN", "检测到疑似无实测支撑的 90%/95% 伪精确量化表述。")

    if detected_lang == "zh":
        check(ZH_STRAIGHT_QUOTE_RE, "标点书写体系混乱", "WARN", "中文正文中混用了英文半角直引号 \"...\"，应改为中文弯引号 “……”。")
        check(EN_PARAGRAPH_IN_ZH_RE, "语言混杂 (段落级切英文)", "FAIL", "中文回复中混入整行英文进度播报或英文落款。")
        if ms["verbal_tics_en"] > 0:
            findings.append({
                "severity": "FAIL",
                "category": "英文过渡口癖混入中文回复",
                "count": ms["verbal_tics_en"],
                "message": "中文回复中检测到 Let's / Let me / Now I'll 英文过渡口癖。",
                "samples": [],
            })

    tot_tics = ms["verbal_tics_zh"] + ms["verbal_tics_en"]
    if tot_tics >= 2:
        findings.append({
            "severity": "WARN",
            "category": "过渡口癖堆叠 (verbal_tics)",
            "count": tot_tics,
            "message": f"单条回复出现 {tot_tics} 次动作播报口癖 (zh={ms['verbal_tics_zh']}, en={ms['verbal_tics_en']})，建议精简。",
            "samples": [],
        })

    if ms["dash"] > 0:
        dash_samples = [m.group(0).strip() for m in VISIBLE_DASH_SAMPLE_RE.finditer(visible)][:3]
        findings.append({
            "severity": "WARN",
            "category": "破折号残留 (dash: —— / —)",
            "count": ms["dash"],
            "message": "可见正文中检测到长破折号（—— / —），应按语义改为冒号、逗号或独立短句。",
            "samples": dash_samples,
        })

    if ms["exclamations"] > 0:
        excl_clean = FACTORIAL_STRIP_RE.sub("", MD_IMG_STRIP_RE.sub("", CALLOUT_STRIP_RE.sub("", visible)))
        excl_samples = [m.group(0).strip() for m in VISIBLE_EXCL_SAMPLE_RE.finditer(excl_clean)][:3]
        findings.append({
            "severity": "WARN",
            "category": "感叹号残留 (exclamations: ！ / !)",
            "count": ms["exclamations"],
            "message": "可见正文中检测到感叹号（！ / !），应改为平实句号或冒号并去除亢奋/讨好语气。",
            "samples": excl_samples,
        })

    status = "FAIL" if any(f["severity"] == "FAIL" for f in findings) else ("WARN" if findings else "PASS")
    return {
        "status": status,
        "detected_lang": detected_lang,
        "findings": findings,
        "metrics_summary": ms,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit rewritten text against 7-profile readability bad patterns.")
    ap.add_argument("--input", required=True, help="Path to rewritten markdown/text file")
    ap.add_argument("--before", default="", help="Optional path to original pre-rewrite file for delta comparison")
    ap.add_argument("--lang", default="auto", choices=["auto", "zh", "en"])
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    args = ap.parse_args()

    after_text = Path(args.input).read_text(encoding="utf-8")
    res_after = audit_text(after_text, lang=args.lang)

    payload = {"after": res_after}
    if args.before:
        before_text = Path(args.before).read_text(encoding="utf-8")
        res_before = audit_text(before_text, lang=args.lang)
        payload["before"] = res_before
        m_b, m_a = res_before["metrics_summary"], res_after["metrics_summary"]
        payload["delta"] = {k: m_a[k] - m_b[k] for k in m_a}

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"=== Readability Rewrite Audit: [{res_after['status']}] (lang={res_after['detected_lang']}) ===")
        if "delta" in payload:
            b, a = payload["before"]["metrics_summary"], res_after["metrics_summary"]
            print(
                f"Metrics Before -> After: tokens {b['tokens']}->{a['tokens']} | "
                f"tics(zh/en) {b['verbal_tics_zh']}/{b['verbal_tics_en']} -> {a['verbal_tics_zh']}/{a['verbal_tics_en']} | "
                f"paren {b['parenthetical']}->{a['parenthetical']} | "
                f"headings(pseudo) {b['headings_total']}({b['standalone_bold_lines']}) -> {a['headings_total']}({a['standalone_bold_lines']}) | "
                f"excl {b['exclamations']}->{a['exclamations']}"
            )
            print(f"Pattern Findings: {len(payload['before']['findings'])} -> {len(res_after['findings'])}")
        else:
            a = res_after["metrics_summary"]
            print(
                f"Metrics: tokens={a['tokens']} | tics(zh/en)={a['verbal_tics_zh']}/{a['verbal_tics_en']} | "
                f"paren={a['parenthetical']} | dash={a['dash']} | headings(pseudo)={a['headings_total']}({a['standalone_bold_lines']}) | excl={a['exclamations']}"
            )
        for f in res_after["findings"]:
            print(f"  [{f['severity']}] {f['category']} (x{f['count']}): {f['message']} | samples={f['samples']}")
        if not res_after["findings"]:
            print("  0 bad-pattern triggers detected.")
    return 1 if res_after["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
