#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""藥師報告／藥物頁正文的語言判定（2027-01-01）。

為什麼有這一支：2026-09-17 就發生過「站的正文不是本站語言」（.claude/lang_mismatch.20260917.json），
當時寫了 .claude/check_report_language.py 量測、清理，但**沒有任何一站把它接進 gate**，
所以 2027-01-01 建站時又發生一次（8 國的報告 prompt 整份是捷克文，UA 據此產了 320 份捷克文報告）。
母 CLAUDE.md「檢查寫成程式，不靠人或 AI 每次讀」：語言正確從此由程式擋，抽樣讀只是額外確認。

跟舊的 check_report_language.py 的差別：
  * 不相依 langdetect（本機與 Actions runner 都沒有這個套件，裝不裝得起來不該決定 gate 跑不跑）。
  * 用書寫系統 + 功能詞頻率判定，規則寫死在本檔，結果可重現、不隨套件版本漂移。
  * 認得 30 站之外的新站語言（cs / sk / uk / bg / ru / mk / sq / uz / sr-ME）。
  * 既掃 data/notes 的報告，也掃 docs/_drugs 的已發布頁面（gate 不需要 data/ 就能跑）。

判定：
  1. 先看書寫系統（漢字／假名／諺文／泰文／阿拉伯文／西里爾／希臘／希伯來／天城體）佔比。
     非拉丁語系一律由書寫系統決定，不交給功能詞（拉丁字母的藥名、英文節錄會干擾）。
  2. 西里爾內部（ru / uk / bg / mk）與拉丁語系用功能詞頻率（whole-word）加上特有字母加權。
  3. 回傳得分最高者；第一名與第二名差距太小時回傳 None（判斷不了，不當成錯）。

藥名、基因符號、劑型、表格、URL、程式區塊與英文仿單節錄都會干擾判定，所以：
  * 先清掉 front matter、HTML、URL、程式區塊、表格分隔列、markdown 標記。
  * 查核框與查核紀錄表（<!-- review:begin ... review:end -->）逐字引用原句與外文節錄，整段不看。
  * 英文的美國仿單節錄（非英文站）會被整段引號包住，照原文保留，但佔比小；判定用整頁比例，
    而且只有「第一名不是本站語言」才算錯，所以一兩段外文節錄不會誤判（以 44 站全量頁面校準過）。
"""
from __future__ import annotations

import re
import unicodedata

# ── 書寫系統 ────────────────────────────────────────────────────────────────
SCRIPTS = {
    "han": r"\u4e00-\u9fff\u3400-\u4dbf",
    "kana": r"\u3040-\u30ff",
    "hangul": r"\uac00-\ud7af\u1100-\u11ff",
    "thai": r"\u0e00-\u0e7f",
    "arabic": r"\u0600-\u06ff\u0750-\u077f",
    "cyrillic": r"\u0400-\u04ff",
    "greek": r"\u0370-\u03ff",
    "hebrew": r"\u0590-\u05ff",
    "devanagari": r"\u0900-\u097f",
    "latin": r"A-Za-z\u00c0-\u024f",
}
SCRIPT_RE = {k: re.compile(f"[{v}]") for k, v in SCRIPTS.items()}

# 書寫系統 → 語言（這些語言不必再用功能詞判）
# 順序有意義：日文正文含大量漢字，先比假名才不會被判成中文（2027-01-01 實測 Jp 390 頁誤判）
SCRIPT_LANG = (("kana", "ja"), ("hangul", "ko"), ("thai", "th"), ("arabic", "ar"), ("han", "zh"))

# ── 功能詞表 ────────────────────────────────────────────────────────────────
# 每種語言取常見、且對鄰近語言有鑑別力的詞；只比對完整單字（小寫）。
WORDS: dict[str, str] = {
    "en": "the of and to in is are for with that this as was by from not be on it has which have an or at can",
    "es": "el la los las de que y en un una para con por se del es son no como su más sobre este esta al",
    "pt": "o a os as de que e em um uma para com por se do da não como sua mais sobre este esta ao dos das é são",
    "fr": "le la les de des et en un une pour avec par se du au aux est sont ne pas dans cette ce sur plus qui",
    "it": "il lo la i gli le di che e in un una per con da del della è sono non come più su questo questa nel",
    "de": "der die das und in den von zu mit für ist sind nicht auf dem des eine einen im bei oder auch als werden",
    "nl": "de het een van en in is zijn voor met op aan door niet dat deze dit bij als worden wordt naar uit ook",
    "da": "og i af til er en et den det for med som på ikke der har kan ved om eller fra blev skal",
    "no": "og i av til er en et den det for med som på ikke der har kan ved om eller fra ble skal",
    "sv": "och i av till är en ett den det för med som på inte där har kan vid om eller från blev ska detta",
    "fi": "ja on ei että se tai kuin ovat sekä mutta myös kun niin ole tämä joka hoitoon käytetään valmisteen",
    "cs": "a je se na v že které pro podle této jsou nebo byl není jako při ale tento také ve který však",
    "sk": "a je sa na v že ktoré pre podľa tejto sú alebo bol nie je ako pri ale tento tiež vo ktorý však",
    "sq": "dhe i e të në për me nga është janë nuk si një kjo ky që ose por edhe ka mund sipas",
    "uz": "va bu uchun bilan yoki emas ham boʻlgan hisoblanadi lekin ammo keyin barcha har qilish kerak",
    "ms": "dan yang untuk dengan pada adalah tidak ini dari atau ke dalam oleh akan boleh juga telah sebagai itu",
    "sh": "i je se na u za da od su ili nije kao ovaj ova koji koje sa ali te po pri nakon",
    "ru": "и в на что с по не для как это то или при из его она они был были также",
    "uk": "і та в на що з по не для як це той або при із його вона вони був були також де",
    "bg": "и в на за от с не е се че като или при това този тази които са но също към",
    "mk": "и во на за од со не е се дека како или при ова овој оваа кои се но исто кон",
}
WORD_SETS = {k: set(v.split()) for k, v in WORDS.items()}

# 特有字母：出現就替該語言加權（每個字母最多加一次，避免單一長字洗分）
MARKS: dict[str, str] = {
    "cs": "řůě",
    "sk": "ôľŕä",
    "pt": "ãõç",
    "es": "ñ¿¡",
    "fr": "çœàèùâêîôû",
    "it": "àèéìòù",
    "de": "äöüß",
    "nl": "ij",          # 只當弱訊號
    "da": "åøæ",
    "no": "åøæ",
    "sv": "åäö",
    "fi": "äöy",
    "sq": "ëç",
    "uz": "ʻoʻgʻ",
    "sh": "čćžšđ",
    "uk": "іїєґ",
    "bg": "ъщ",
    "mk": "ѓќјљњџѐ",
    "ru": "ыэёъ",
}
MARK_W = 0.004  # 一個特有字母的加權，約等於一個常見功能詞出現 0.4% 的份量

# 書寫系統分組：同一組內的語言才用功能詞互比
LATIN = ("en", "es", "pt", "fr", "it", "de", "nl", "da", "no", "sv", "fi",
         "cs", "sk", "sq", "uz", "ms", "sh")
CYRILLIC = ("ru", "uk", "bg", "mk")

# 可接受的等價組（語言學上近到不該用程式硬分，或 30 站慣例如此）
EQUIV: dict[str, set[str]] = {
    "da": {"da", "no"}, "no": {"no", "da"},      # 丹麥文／書面挪威文的功能詞幾乎相同
    "ms": {"ms", "id"},                          # 馬來文／印尼文
    "sh": {"sh"},                                # 蒙特內哥羅（拉丁）＝塞/克/波共同體
    "zh": {"zh"},
}

# 站台 lang 欄位 → 本表的語言碼
def base_lang(lang: str) -> str:
    """docs/_config.yml 的 lang（en-AU、zh-Hant-HK、sr-ME…）→ 判定用的語言碼。"""
    l = (lang or "").strip().strip('"\'').lower()
    if l.startswith("zh"):
        return "zh"
    if l.startswith("sr") or l in ("hr", "bs", "me", "sh"):
        return "sh"
    if l.startswith("nb") or l.startswith("nn"):
        return "no"
    return l.split("-")[0]


def accepted(want: str) -> set[str]:
    w = base_lang(want)
    return EQUIV.get(w, {w})


# ── 清理 ────────────────────────────────────────────────────────────────────
RE_FRONT = re.compile(r"\A---\n.*?\n---\n", re.S)
RE_REVIEW = re.compile(r"<!-- review:begin.*?<!-- review:end[^>]*-->", re.S)
RE_CODE = re.compile(r"```.*?```", re.S)
RE_HTMLC = re.compile(r"<!--.*?-->", re.S)


def clean(text: str, drop_front: bool = True) -> str:
    """留下可判定語言的散文；表格、URL、程式區塊、查核區塊、markdown 標記都拿掉。"""
    t = text
    if drop_front:
        t = RE_FRONT.sub(" ", t)
    t = RE_REVIEW.sub(" ", t)          # 查核框與查核紀錄表逐字引用原句與外文節錄
    t = RE_CODE.sub(" ", t)
    t = RE_HTMLC.sub(" ", t)
    t = re.sub(r"`[^`]*`", " ", t)
    t = re.sub(r"https?://\S+", " ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = "\n".join(l for l in t.splitlines() if not l.lstrip().startswith("|"))  # 表格（多為原文欄位）
    t = re.sub(r"[#*_>\[\]()|~=+-]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


WORD_RE = re.compile(r"[^\W\d_]+", re.UNICODE)


def script_share(text: str) -> dict[str, float]:
    n = max(len(text), 1)
    return {k: len(r.findall(text)) / n for k, r in SCRIPT_RE.items()}


def detect(text: str, margin: float = 0.15) -> tuple[str | None, dict[str, float]]:
    """回傳 (語言碼 或 None, 各語言得分)。分不出來（第一二名太近）回 None。"""
    sh = script_share(text)
    for s, lang in SCRIPT_LANG:
        thr = 0.02 if s == "kana" else 0.05
        if sh[s] > thr:
            return lang, {lang: sh[s]}
    pool = CYRILLIC if sh["cyrillic"] > 0.20 else LATIN
    words = [w.lower() for w in WORD_RE.findall(text)]
    if len(words) < 25:
        return None, {}
    n = len(words)
    from collections import Counter
    c = Counter(words)
    low = text.lower()
    scores: dict[str, float] = {}
    for lang in pool:
        hit = sum(c[w] for w in WORD_SETS[lang])
        s = hit / n
        for ch in set(MARKS.get(lang, "")):
            if ch in low:
                s += MARK_W
        scores[lang] = round(s, 5)
    rank = sorted(scores.items(), key=lambda kv: -kv[1])
    if not rank or rank[0][1] <= 0.01:
        return None, scores
    if len(rank) > 1 and rank[1][1] > 0 and (rank[0][1] - rank[1][1]) / rank[0][1] < margin:
        # 第一二名太近：等價組（da/no、ms/id）照第一名，其餘當判斷不了
        if base_lang(rank[0][0]) in EQUIV and rank[1][0] in EQUIV.get(rank[0][0], ()):
            return rank[0][0], scores
        return None, scores
    return rank[0][0], scores


# 簡體字（中文站用繁體；只挑不會出現在繁體正文的字）
SIMPLIFIED = set("药适应证级预测据这个们说时发长间导后体华风专业临药价药")
SIMP_ONLY = set("药适应证级预测这个们说时发长间导后体华风专业临价证药")


def check_text(text: str, want: str, min_words: int = 25) -> str | None:
    """None＝通過；否則回傳不通過的理由（已是可以直接印給人看的句子）。"""
    t = clean(text)
    if len(WORD_RE.findall(t)) < min_words and len(t) < 120:
        return None  # 太短（多為轉址頁），判不準就不判
    got, scores = detect(t)
    if got is None:
        return None
    if got in accepted(want):
        return None
    top = "、".join(f"{k}={v}" for k, v in sorted(scores.items(), key=lambda kv: -kv[1])[:3])
    return f"判定為 {got}（本站 {base_lang(want)}；{top}）"


# ── 第二條、獨立的規則：不該出現的書寫系統 ────────────────────────────────
# 「整頁投票」抓不到「整體正確、只有一段或一個字是別的語言」的情形（2027-01-01 實測：
# Us 的 IgG1қ、Dk 的 auraфasen、Au 的「多毛症」標題、SA 的「ال供」）。CZTxGNN 2026-12-26 建站時
# 已經針對西里爾字母做過同一件事，這裡把它一般化到 44 站。
# 片假名中點「・」是中日韓共用的標點（Tw 的「有效・單方」、Kr 的「상・하부」），不算日文。
PURITY = {
    "han": r"\u4e00-\u9fff\u3400-\u4dbf",
    "kana": r"\u3041-\u309f\u30a1-\u30fa\u30fc-\u30ff",   # 去掉 U+30FB「・」
    "hangul": r"\uac00-\ud7af\u1100-\u11ff",
    "thai": r"\u0e00-\u0e7f",
    "arabic": r"\u0600-\u06ff\u0750-\u077f",
    "cyrillic": r"\u0400-\u04ff",
    "hebrew": r"\u0590-\u05ff",
    "devanagari": r"\u0900-\u097f",
}
PURITY_RE = {k: re.compile(f"[{v}]") for k, v in PURITY.items()}
# 各語言本來就會用到的書寫系統（拉丁字母到處都有，不檢查）
OWN_SCRIPTS = {
    "zh": {"han"}, "ja": {"kana", "han"}, "ko": {"hangul", "han"},
    "th": {"thai"}, "ar": {"arabic"},
    "ru": {"cyrillic"}, "uk": {"cyrillic"}, "bg": {"cyrillic"}, "mk": {"cyrillic"},
}


def script_problems(text: str, want: str, allow=()) -> list[str]:
    """回傳 ['han:3 「多毛症」', ...]；allow 是該站資料源本來就會帶的書寫系統（例 LB 的阿拉伯文）。"""
    own = set(OWN_SCRIPTS.get(base_lang(want), ())) | set(allow)
    body = RE_REVIEW.sub(" ", RE_FRONT.sub(" ", text))   # 查核框逐字引用原句，不算
    out = []
    for name, rx in PURITY_RE.items():
        if name in own:
            continue
        hit = rx.findall(body)
        if hit:
            out.append(f"{name}:{len(hit)} 「{''.join(dict.fromkeys(hit))[:12]}」")
    return out


# ── 第三條：報告 prompt 宣告的輸出語言 ────────────────────────────────────
# 2027-01-01 的事故是「prompt 整份是捐出站的語言」，報告產完才看得出來。產報告之前先驗 prompt 最省。
LANG_NAME = {
    "ar": "Arabic", "bg": "Bulgarian", "cs": "Czech", "da": "Danish", "de": "German",
    "en": "English", "es": "Spanish", "fi": "Finnish", "fr": "French", "it": "Italian",
    "ja": "Japanese", "ko": "Korean", "mk": "Macedonian", "ms": "Malay", "nl": "Dutch",
    "no": "Norwegian", "pt": "Portuguese", "ru": "Russian", "sk": "Slovak", "sq": "Albanian",
    "sh": "Montenegrin", "sv": "Swedish", "th": "Thai", "uk": "Ukrainian", "uz": "Uzbek",
    "zh": "Chinese",
}
_DECL = re.compile(r"Write the ENTIRE report in ([A-Z][A-Za-z()\- ]+?)[,.]")
_ALSO = re.compile(r"(?:translate them into|understandable) ([A-Z][a-z]+)")
_RULES_MARK = "## Hard rules — regulatory facts that go out of date"


def prompt_lang_problems(text: str, want: str) -> list[str]:
    """prompt 裡宣告的輸出語言是不是本站的。want 是 docs/_config.yml 的 lang。"""
    name = LANG_NAME.get(base_lang(want))
    if name is None:
        return [f"report_lang.LANG_NAME 還沒登記語言碼 {base_lang(want)}，請先補（不要猜）"]
    body = text.split(_RULES_MARK)[0]          # 共用禁則是樣板，裡面拿捷克當反例
    out = []
    decl = _DECL.findall(body)
    if not decl:
        out.append("prompt 沒有「Write the ENTIRE report in …」這一句，輸出語言沒有宣告")
    for d in decl:
        if name.lower() not in d.strip().lower():
            out.append(f"prompt 宣告輸出語言 {d.strip()}，本站是 {name}")
    for m in _ALSO.finditer(body):
        if m.group(1) in set(LANG_NAME.values()) and m.group(1) != name:
            out.append(f"prompt 寫「{m.group(0)}」，本站是 {name}")
    return out
