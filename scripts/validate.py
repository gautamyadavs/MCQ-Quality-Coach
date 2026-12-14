#!/usr/bin/env python3
"""
validate.py — Deterministic pre-checks for the 20 item-writing flaws, plus
parallel-form slot auditing for multi-form item banks.

Run this BEFORE the LLM audit. It catches the IWFs that can be detected
by rules alone, freeing the LLM critique to focus on the harder semantic
flaws (#1 ambiguity, #2 plausibility, #5 gratuitous detail, #7 convergence,
#8 logical clues, #13 unfocused stem, #18 multiple defensible answers,
#20 pre-course common-sense / reading-only solvability).

Usage (single item):
    python validate.py < item.json
    python validate.py item.json
    python validate.py --stdin

Usage (parallel-form slot across Form A..D):
    python validate.py --parallel-slot form_a.json form_b.json form_c.json form_d.json
    python validate.py --parallel-slot items_array.json

Input JSON schema (single item):
    {
        "stem": "string — the question stem",
        "options": ["string", "string", ...],
        "correct_index": 0  // 0-based index of correct option
    }

Output: JSON report with one entry per checkable IWF criterion (plus cross-form
retake-cue diagnostics when --parallel-slot is used).
"""

from collections import Counter
import json
import os
import re
import sys


# Criteria covered deterministically. Others (1, 2, 5, 7, 8, 13, 18, 20) are
# semantic and left to the LLM audit.
DETERMINISTIC_CRITERIA = [3, 4, 6, 9, 10, 11, 12, 14, 15, 16, 17, 19]

STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "of", "in", "on", "at", "to", "for", "with", "by", "from", "about",
    "and", "or", "but", "not", "as", "if", "then", "than", "that", "this",
    "these", "those", "it", "its", "his", "her", "their", "our", "your",
    "which", "what", "how", "why", "when", "where", "who", "whom",
    "do", "does", "did", "have", "has", "had", "can", "could", "should",
    "would", "will", "may", "might", "best", "most", "more", "less",
}


def check_3_none_of_above(options: list[str]) -> dict:
    """IWF #3: 'None of the above' detection."""
    pattern = re.compile(r"\bnone of (the )?above\b", re.IGNORECASE)
    matches = [i for i, opt in enumerate(options) if pattern.search(opt)]
    return {
        "criterion": 3,
        "name": "None of the above",
        "status": "Flagged" if matches else "Pass",
        "evidence": f"NOTA appears in option(s) {matches}" if matches else "No NOTA detected",
    }


def _length_ratio(options: list[str], correct_index: int) -> float | None:
    if not options or correct_index < 0 or correct_index >= len(options):
        return None
    distractor_lens = [len(opt) for i, opt in enumerate(options) if i != correct_index]
    if not distractor_lens:
        return None
    avg_distractor = sum(distractor_lens) / len(distractor_lens)
    if avg_distractor == 0:
        return None
    return len(options[correct_index]) / avg_distractor


def check_4_length_cue(options: list[str], correct_index: int) -> dict:
    """IWF #4: Correct answer noticeably longer than distractors."""
    if not options or correct_index >= len(options):
        return {"criterion": 4, "name": "Length cue", "status": "Not applicable", "evidence": "Invalid input"}

    correct_len = len(options[correct_index])
    distractor_lens = [len(opt) for i, opt in enumerate(options) if i != correct_index]
    if not distractor_lens:
        return {"criterion": 4, "name": "Length cue", "status": "Not applicable", "evidence": "No distractors"}

    avg_distractor = sum(distractor_lens) / len(distractor_lens)
    if avg_distractor == 0:
        return {"criterion": 4, "name": "Length cue", "status": "Not applicable", "evidence": "Zero-length distractors"}

    ratio = correct_len / avg_distractor

    if ratio >= 1.5:
        status = "Flagged"
        evidence = f"Correct answer is {ratio:.2f}x average distractor length ({correct_len} vs {avg_distractor:.0f} chars)"
    elif ratio >= 1.25:
        status = "Minor risk"
        evidence = f"Correct answer is {ratio:.2f}x average distractor length"
    else:
        status = "Pass"
        evidence = f"Correct answer length ratio: {ratio:.2f}x"

    return {"criterion": 4, "name": "Length cue", "status": status, "evidence": evidence}


def check_6_truefalse_options(options: list[str]) -> dict:
    """IWF #6: True/false-style independent declarative options."""
    period_count = sum(1 for opt in options if opt.strip().endswith("."))
    long_count = sum(1 for opt in options if len(opt.split()) >= 8)

    if period_count >= len(options) * 0.75 and long_count >= len(options) * 0.5:
        return {
            "criterion": 6,
            "name": "True/false-style options",
            "status": "Minor risk",
            "evidence": f"{period_count}/{len(options)} options end in periods and {long_count} are long-form; check for parallel structure",
        }
    return {"criterion": 6, "name": "True/false-style options", "status": "Pass", "evidence": "Options appear to be parallel completions"}


def check_9_all_of_above(options: list[str]) -> dict:
    """IWF #9: 'All of the above' detection."""
    pattern = re.compile(r"\ball of (the )?above\b", re.IGNORECASE)
    matches = [i for i, opt in enumerate(options) if pattern.search(opt)]
    return {
        "criterion": 9,
        "name": "All of the above",
        "status": "Flagged" if matches else "Pass",
        "evidence": f"AOTA appears in option(s) {matches}" if matches else "No AOTA detected",
    }


def check_10_incomplete_stem(stem: str) -> dict:
    """IWF #10: Fill-in-the-blank or incomplete stem."""
    stripped = stem.rstrip()
    has_blank = bool(re.search(r"_{2,}", stripped))
    ends_with_question = stripped.endswith("?") or stripped.endswith(":")
    ends_with_period = stripped.endswith(".")
    ends_with_directive = bool(re.search(r"(which|what|how|why|when|where|select|choose|identify)\b.*[.?:]?\s*$", stripped, re.IGNORECASE))

    if has_blank:
        return {"criterion": 10, "name": "Incomplete stem", "status": "Flagged", "evidence": "Stem contains fill-in blank (___)"}
    if not (ends_with_question or ends_with_period) and not ends_with_directive:
        return {"criterion": 10, "name": "Incomplete stem", "status": "Minor risk", "evidence": "Stem does not end in a question mark, period, or clear directive"}
    return {"criterion": 10, "name": "Incomplete stem", "status": "Pass", "evidence": "Stem appears complete"}


def check_11_absolutes(options: list[str]) -> dict:
    """IWF #11: Absolute terms (always, never, all, none, every)."""
    absolutes = ["always", "never", "all", "none", "every", "no one", "everyone"]
    pattern = re.compile(r"\b(" + "|".join(absolutes) + r")\b", re.IGNORECASE)

    flagged_options = []
    for i, opt in enumerate(options):
        if pattern.search(opt):
            flagged_options.append(i)

    if len(flagged_options) >= 2:
        return {
            "criterion": 11,
            "name": "Absolute terms",
            "status": "Flagged",
            "evidence": f"Absolutes detected in options {flagged_options}",
        }
    if len(flagged_options) == 1:
        return {
            "criterion": 11,
            "name": "Absolute terms",
            "status": "Minor risk",
            "evidence": f"Absolute term in option {flagged_options[0]} — verify it's defensible",
        }
    return {"criterion": 11, "name": "Absolute terms", "status": "Pass", "evidence": "No absolute terms"}


def _tokenize(text: str) -> set[str]:
    """Lowercase content-word tokenization, stripped of stop words."""
    words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
    return {w for w in words if w not in STOP_WORDS}


def check_12_word_repeat(stem: str, options: list[str], correct_index: int) -> dict:
    """IWF #12: Distinctive word from stem appears only in correct answer."""
    if correct_index >= len(options):
        return {"criterion": 12, "name": "Word repeat from stem", "status": "Not applicable", "evidence": "Invalid input"}

    stem_words = _tokenize(stem)
    correct_words = _tokenize(options[correct_index])
    distractor_words = set()
    for i, opt in enumerate(options):
        if i != correct_index:
            distractor_words |= _tokenize(opt)

    # Words that appear in stem AND correct answer but NOT in any distractor
    cuing_words = stem_words & correct_words - distractor_words

    if cuing_words:
        return {
            "criterion": 12,
            "name": "Word repeat from stem",
            "status": "Flagged",
            "evidence": f"Word(s) {sorted(cuing_words)} appear in stem and correct answer but no distractor",
        }
    return {"criterion": 12, "name": "Word repeat from stem", "status": "Pass", "evidence": "No cuing word repeats detected"}


def check_14_ktype(options: list[str]) -> dict:
    """IWF #14: K-type combination options ('A and B only', 'all of A, B, C')."""
    patterns = [
        re.compile(r"\b(only|both|all of)\b.*\b(and|,)\b", re.IGNORECASE),
        re.compile(r"\b[A-D]\s+and\s+[A-D]\b", re.IGNORECASE),
        re.compile(r"\b(option|options)\s+[A-D]", re.IGNORECASE),
    ]
    flagged = []
    for i, opt in enumerate(options):
        for p in patterns:
            if p.search(opt):
                flagged.append(i)
                break

    if flagged:
        return {
            "criterion": 14,
            "name": "K-type options",
            "status": "Flagged",
            "evidence": f"K-type combination structure in option(s) {flagged}",
        }
    return {"criterion": 14, "name": "K-type options", "status": "Pass", "evidence": "No K-type combination options"}


def _opening_class(option: str) -> str:
    """Classify the grammatical opening structure of an option."""
    words = re.findall(r"\b\w+\b", option.lower())
    if not words:
        return "empty"
    first = words[0]
    second = words[1] if len(words) > 1 else ""
    if first in {"a", "an", "the"}:
        return "article+noun-phrase"
    if first == "to":
        return "infinitive"
    if first.endswith("ing"):
        return "gerund/participle"
    if first.endswith("ed"):
        return "past/participle"
    if first.endswith(("tion", "ment", "ness", "ity")):
        return "noun-like"
    if second in {"is", "are", "was", "were", "will", "can", "should"}:
        return "clause"
    return "other"


def check_15_grammatical_cue(stem: str, options: list[str]) -> dict:
    """IWF #15: Article cue ('a' vs 'an') or part-of-speech mismatch."""
    stripped = stem.rstrip().rstrip(":._-—")
    article_match = re.search(r"\b(an?)\s*$", stripped, re.IGNORECASE)

    if article_match:
        article = article_match.group(1).lower()
        vowel_start = re.compile(r"^[aeiouAEIOU]")
        consonant_start = re.compile(r"^[^aeiouAEIOU\s]")
        vowel_options = [i for i, opt in enumerate(options) if vowel_start.match(opt.strip())]
        consonant_options = [i for i, opt in enumerate(options) if consonant_start.match(opt.strip())]

        if article == "an" and len(vowel_options) < len(options) and len(vowel_options) > 0:
            return {
                "criterion": 15,
                "name": "Grammatical cue",
                "status": "Flagged",
                "evidence": f"Stem ends with 'an'; only options {vowel_options} start with vowels",
            }
        if article == "a" and len(consonant_options) < len(options) and len(consonant_options) > 0:
            return {
                "criterion": 15,
                "name": "Grammatical cue",
                "status": "Flagged",
                "evidence": f"Stem ends with 'a'; only options {consonant_options} start with consonants",
            }

    classes = [_opening_class(opt) for opt in options]
    non_other = [c for c in classes if c not in {"other", "empty"}]
    unique_classes = set(classes)

    if len(options) >= 3 and len(unique_classes) > 1 and len(non_other) >= 2:
        counts = {cls: classes.count(cls) for cls in unique_classes}
        isolated = [cls for cls, count in counts.items() if count == 1 and cls not in {"other", "empty"}]
        if isolated:
            return {
                "criterion": 15,
                "name": "Grammatical cue",
                "status": "Minor risk",
                "evidence": f"Options begin with mixed structures: {classes} — verify parallel structure",
            }

    return {"criterion": 15, "name": "Grammatical cue", "status": "Pass", "evidence": "No obvious grammatical cue"}


def check_16_numerical_order(options: list[str]) -> dict:
    """IWF #16: Numerical options out of sequential order."""
    nota_pattern = re.compile(r"\b(none|all) of (the )?above\b", re.IGNORECASE)
    numbers = []
    for opt in options:
        if nota_pattern.search(opt):
            continue
        m = re.match(r"^\s*([\d,]+(?:\.\d+)?)", opt)
        if m:
            try:
                numbers.append(float(m.group(1).replace(",", "")))
            except ValueError:
                return {"criterion": 16, "name": "Numerical order", "status": "Not applicable", "evidence": "Mixed numerical and non-numerical options"}
        else:
            return {"criterion": 16, "name": "Numerical order", "status": "Not applicable", "evidence": "Not all options are numerical"}

    if len(numbers) < 2:
        return {"criterion": 16, "name": "Numerical order", "status": "Not applicable", "evidence": "Fewer than 2 numerical options"}

    is_ascending = all(numbers[i] <= numbers[i + 1] for i in range(len(numbers) - 1))
    is_descending = all(numbers[i] >= numbers[i + 1] for i in range(len(numbers) - 1))

    if is_ascending or is_descending:
        return {"criterion": 16, "name": "Numerical order", "status": "Pass", "evidence": f"Numbers in {'ascending' if is_ascending else 'descending'} order"}
    return {
        "criterion": 16,
        "name": "Numerical order",
        "status": "Flagged",
        "evidence": f"Numerical options out of monotonic order: {numbers}",
    }


def check_17_vague_qualifiers(options: list[str], correct_index: int) -> dict:
    """IWF #17: Vague qualifiers (often, usually, mostly, frequently, generally)."""
    qualifiers = ["often", "usually", "mostly", "frequently", "generally", "sometimes", "tends to", "typically"]
    pattern = re.compile(r"\b(" + "|".join(qualifiers) + r")\b", re.IGNORECASE)

    correct_has = bool(pattern.search(options[correct_index])) if correct_index < len(options) else False
    distractors_have = [i for i, opt in enumerate(options) if i != correct_index and pattern.search(opt)]

    if correct_has and not distractors_have:
        return {
            "criterion": 17,
            "name": "Vague qualifiers",
            "status": "Flagged",
            "evidence": "Vague qualifier appears only in correct answer (cuing risk)",
        }
    if correct_has or distractors_have:
        return {
            "criterion": 17,
            "name": "Vague qualifiers",
            "status": "Minor risk",
            "evidence": f"Vague qualifiers present; correct={correct_has}, distractors={distractors_have}. Verify distribution doesn't cue answer.",
        }
    return {"criterion": 17, "name": "Vague qualifiers", "status": "Pass", "evidence": "No vague qualifiers"}


def check_19_negative_wording(stem: str) -> dict:
    """IWF #19: Negative wording (NOT, EXCEPT, LEAST) without typographic emphasis."""
    matches = []
    for match in re.finditer(r"\b(not|except|least)\b", stem, flags=re.IGNORECASE):
        term = match.group(1)
        window_start = max(0, match.start() - 4)
        context = stem[window_start:match.end()].lower()
        if term.lower() == "least" and "at least" in context:
            continue
        matches.append(match)

    if not matches:
        return {"criterion": 19, "name": "Negative wording", "status": "Pass", "evidence": "Stem is positively worded"}

    marked_terms = []
    unmarked_terms = []
    lower_stem = stem.lower()
    for match in matches:
        term = match.group(1)
        term_lower = term.lower()
        markdown_marked = f"**{term_lower}**" in lower_stem or f"*{term_lower}*" in lower_stem
        uppercase_marked = term.isupper() and len(term) > 1
        if markdown_marked or uppercase_marked:
            marked_terms.append(term)
        else:
            unmarked_terms.append(term)

    if unmarked_terms:
        return {
            "criterion": 19,
            "name": "Negative wording",
            "status": "Flagged",
            "evidence": f"Unmarked negative wording detected: {unmarked_terms}",
        }
    return {
        "criterion": 19,
        "name": "Negative wording",
        "status": "Minor risk",
        "evidence": f"Negative wording present with emphasis: {marked_terms} — verify safety-critical or explicit user request",
    }


def validate_item(item: dict) -> dict:
    """Run all deterministic checks on an MCQ item."""
    stem = item.get("stem", "")
    options = item.get("options", [])
    correct_index = item.get("correct_index", 0)

    if not stem or not options:
        return {"error": "Missing stem or options", "results": []}

    results = [
        check_3_none_of_above(options),
        check_4_length_cue(options, correct_index),
        check_6_truefalse_options(options),
        check_9_all_of_above(options),
        check_10_incomplete_stem(stem),
        check_11_absolutes(options),
        check_12_word_repeat(stem, options, correct_index),
        check_14_ktype(options),
        check_15_grammatical_cue(stem, options),
        check_16_numerical_order(options),
        check_17_vague_qualifiers(options, correct_index),
        check_19_negative_wording(stem),
    ]

    flagged = [r for r in results if r["status"] == "Flagged"]
    minor = [r for r in results if r["status"] == "Minor risk"]

    return {
        "summary": {
            "flagged_count": len(flagged),
            "minor_risk_count": len(minor),
            "deterministic_criteria_checked": len(DETERMINISTIC_CRITERIA),
            "semantic_criteria_remaining": [1, 2, 5, 7, 8, 13, 18, 20],
            "note": "Criteria 1, 2, 5, 7, 8, 13, 18, 20 require LLM-based semantic evaluation in the next audit step (including #20 untrained-novice common-sense/reading ceiling check).",
        },
        "results": results,
    }


def validate_parallel_slot(named_items: list[tuple[str, dict]]) -> dict:
    """Audit a set of parallel-form items for one KC slot across forms."""
    key_words: Counter[str] = Counter()
    distractor_words: Counter[str] = Counter()
    key_outlier_classes: Counter[str] = Counter()
    per_form: list[dict] = []
    answer_key_letters: list[str] = []

    for label, item in named_items:
        report = validate_item(item)
        options = item.get("options", [])
        correct_index = item.get("correct_index", 0)
        ratio = _length_ratio(options, correct_index)
        key_letter = chr(ord("A") + correct_index) if 0 <= correct_index < 26 else str(correct_index)
        answer_key_letters.append(key_letter)

        classes = [_opening_class(opt) for opt in options]
        if 0 <= correct_index < len(classes):
            key_cls = classes[correct_index]
            if key_cls not in {"other", "empty"} and classes.count(key_cls) == 1:
                key_outlier_classes[key_cls] += 1

        for idx, opt in enumerate(options):
            tokens = _tokenize(opt)
            if idx == correct_index:
                key_words.update(tokens)
            else:
                distractor_words.update(tokens)

        per_form.append({
            "form": label,
            "correct_index": correct_index,
            "correct_letter": key_letter,
            "correct_length_ratio": round(ratio, 2) if ratio is not None else None,
            "opening_structures": classes,
            "flagged_count": report.get("summary", {}).get("flagged_count", 0),
            "minor_risk_count": report.get("summary", {}).get("minor_risk_count", 0),
            "report": report,
        })

    cross_form_key_only_words = {
        word: count
        for word, count in sorted(key_words.items())
        if count >= 2 and distractor_words[word] == 0
    }
    recurring_key_opening_outliers = {
        cls: count
        for cls, count in sorted(key_outlier_classes.items())
        if count >= 2
    }

    warnings: list[str] = []
    total_flagged = sum(f["flagged_count"] for f in per_form)
    total_minor = sum(f["minor_risk_count"] for f in per_form)

    if total_flagged > 0:
        warnings.append(f"{total_flagged} deterministic IWF flag(s) across forms")
    if cross_form_key_only_words:
        warnings.append(
            f"Cross-form retake cue: word(s) {list(cross_form_key_only_words.keys())} appear in >=2 keys and 0 distractors"
        )
    if len(named_items) >= 3 and len(set(answer_key_letters)) == 1:
        warnings.append(
            f"All {len(named_items)} forms use identical answer key '{answer_key_letters[0]}'"
        )
    if recurring_key_opening_outliers:
        warnings.append(
            f"Recurring grammatical opening outlier in key across >=2 forms: {recurring_key_opening_outliers}"
        )

    return {
        "slot_summary": {
            "forms_checked": len(named_items),
            "status": "Pass" if not warnings else "Flagged",
            "total_flagged_count": total_flagged,
            "total_minor_risk_count": total_minor,
            "answer_key_sequence": answer_key_letters,
            "answer_key_distribution": dict(Counter(answer_key_letters)),
            "cross_form_key_only_words": cross_form_key_only_words,
            "recurring_key_opening_outliers": recurring_key_opening_outliers,
            "warnings": warnings,
            "note": "Also complete the LLM semantic parallel-form checks: distractor strength ranking, Pre/Post misconception symmetry, and #20 untrained-novice common-sense ceiling check.",
        },
        "forms": per_form,
    }


def _load_parallel_items(args: list[str]) -> list[tuple[str, dict]]:
    if not args or args == ["--stdin"]:
        payload = json.load(sys.stdin)
        if not isinstance(payload, list):
            raise ValueError("--parallel-slot with stdin expects a JSON array of item objects")
        return [(f"form_{i + 1}", item) for i, item in enumerate(payload)]

    if len(args) == 1:
        with open(args[0]) as f:
            payload = json.load(f)
        if isinstance(payload, list):
            return [(f"form_{i + 1}", item) for i, item in enumerate(payload)]
        return [(os.path.basename(args[0]), payload)]

    named: list[tuple[str, dict]] = []
    for path in args:
        with open(path) as f:
            payload = json.load(f)
        if isinstance(payload, list):
            for idx, sub in enumerate(payload):
                named.append((f"{os.path.basename(path)}[{idx}]", sub))
        else:
            named.append((os.path.basename(path), payload))
    return named


def main():
    args = sys.argv[1:]
    if args and args[0] == "--parallel-slot":
        named_items = _load_parallel_items(args[1:])
        report = validate_parallel_slot(named_items)
        print(json.dumps(report, indent=2))
        return

    if args and args[0] != "--stdin":
        with open(args[0]) as f:
            item = json.load(f)
    else:
        item = json.load(sys.stdin)

    report = validate_item(item)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
