#!/usr/bin/env python3
"""新聞關鍵字的藥物連結（2026-12-02 起）。

data/news/keywords.json 每個適應症關鍵字掛著哪些藥物，由這支依現行藥物資料重算：
- related_drugs：預測適應症（docs/data/search-index.json 的 indications，已排除撤回的預測）跟此關鍵字對得上的藥。
  related_basis 記每個藥是哪幾個預測適應症（名稱、證據等級）對上的。
- original_drugs：原適應症（docs/data/drugs.json 的 original_indication，＝藥物頁的原適應症）裡有此關鍵字的藥。
  這不是預測，頁面要分開寫。

以前（generate_news_keywords.py）兩種混在 related_drugs，適應症新聞頁卻一律寫成「預測適應症可能相關」；
通用關鍵字（癌症等）又用子字串比對，「malignant hypertensive renal disease」「malignant hyperthermia」
「benign neoplasm」被當成癌症、「human herpesvirus 8-related tumor」被當成帶狀皰疹。
這裡改成整詞比對加排除字樣（GENERIC_RULES，每條附理由）。

關鍵字清單本身（在地同義詞、商品名）不動；只重算藥物連結，沒有任何藥物的關鍵字拿掉。
news-monitor 排程每小時在 process_news.py 前跑（藥物頁改了等級、撤回預測也會跟上）；
check_seo_docs.py 用 check() 擋「keywords.json 跟重算結果不一致」。

用法：
  python3 scripts/news_links.py            # 重算並寫回 data/news/keywords.json（與 docs/data/keywords.json）
  python3 scripts/news_links.py --check    # 只比對，不一致就 exit 1
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import news_lang  # noqa: E402

SITE = news_lang.site_for(ROOT)
KW_FILES = [ROOT / "data" / "news" / "keywords.json", ROOT / "docs" / "data" / "keywords.json"]
SYN_FILE = ROOT / "data" / "news" / "synonyms.json"
AUTO_FILE = ROOT / "data" / "news" / "synonyms_auto.json"  # 預測適應症在地同義詞（scripts/build_news_synonyms.py）
INDEX_FILE = ROOT / "docs" / "data" / "search-index.json"
DRUGS_FILE = ROOT / "docs" / "data" / "drugs.json"  # original_indication 全文（search-index 的 original 截 50 字）

# 通用關鍵字：鍵＝synonyms.json 的鍵（去掉開頭底線、小寫），預測適應症英文名「整詞」含 include 任一、且不含 exclude 任一才算。
GENERIC_RULES = {
    "generic_cancer": {
        "include": ["cancer", "carcinoma", "adenocarcinoma", "tumor", "tumour", "neoplasm", "leukemia", "leukaemia",
                    "lymphoma", "melanoma", "sarcoma", "myeloma", "mesothelioma", "blastoma", "neuroblastoma",
                    "glioblastoma", "glioma", "malignancy", "malignant neoplasm", "malignant tumor"],
        # benign／premalignant 不是癌；malignant hypertension／hyperthermia／catarrh 的 malignant 不是癌症的意思
        "exclude": ["benign", "premalignant", "pre-malignant", "tumor lysis", "tumor necrosis", "myofibroblastoma"],
        # 醫學複合字（rhabdomyosarcoma、liposarcoma、adenocarcinoma、neuroblastoma）：字根前面可以接字母，只要求右邊是字尾
        "suffix": True,
    },
    "cardiovascular": {
        "include": ["cardiovascular", "atherosclerosis", "arteriosclerosis", "coronary", "vascular disease"],
        "exclude": [],
    },
    "heart_disease": {
        "include": ["heart disease", "heart failure", "cardiac", "myocardial", "arrhythmia", "angina", "cardiomyopathy"],
        "exclude": [],
    },
    "stroke": {"include": ["stroke", "ischemic stroke", "cerebrovascular"], "exclude": []},
    # 只寫 herpes 會把 human herpesvirus 8-related tumor（Kaposi 肉瘤）當成帶狀皰疹
    "herpes zoster": {"include": ["herpes zoster", "zoster", "varicella"], "exclude": []},
    "dementia": {"include": ["dementia", "alzheimer", "cognitive impairment"], "exclude": []},
    "pancreatic cancer": {"include": ["pancreatic cancer", "pancreatic carcinoma", "pancreatic neoplasm",
                                      "pancreatic adenocarcinoma"], "exclude": ["benign"]},
    # 以前另有 estrogen-receptor、hormone-resistant：那是乳癌分型，不是更年期
    # 2026-12-02：只認更年期本身；postmenopausal X（停經後萎縮性陰道炎、停經後骨質疏鬆）是另一個病
    "menopause": {"include": ["menopause", "menopausal syndrome", "menopausal disorder", "perimenopausal",
                              "climacteric"], "exclude": ["postmenopausal"]},
}

# 各站人工同義詞表（synonyms.json）的通用大類鍵寫法不同（Tw 用 _generic_cancer，多數站用 cancer），對到同一條規則
GENERIC_ALIAS = {"cancer": "generic_cancer", "heart disease": "heart_disease", "cardiovascular disease": "cardiovascular"}


# 預測病名本身就是泛稱（MONDO 的「disease」等）：英文新聞幾乎每篇都有這個字（2026-12-02 量測 27 站有預測叫「disease」，
# Ca 一個條目連 192 個藥）。照大類詞處理：只連 L1–L4 預測、不比原適應症
GENERIC_EN = {"disease", "disorder", "syndrome", "infection", "infectious disease", "inflammation", "pain", "injury",
              "lesion", "deficiency", "poisoning", "allergy", "hypersensitivity", "anomaly", "neoplasm", "tumor",
              "tumour", "abnormality", "illness"}


def _word(pat: str, text: str, suffix: bool = False) -> bool:
    left = "" if suffix else r"(?<![a-z0-9])"
    return re.search(left + re.escape(pat) + r"(?![a-z0-9])", text) is not None


# 2026-12-02 用戶決定：通用大類詞（癌症、腫瘤、心臟病…）與太寬的在地詞只連 L1–L4 的預測；
# L5 的預測只能經專指病名連到新聞（避免每則癌症新聞都掛到只靠一個 L5 罕見癌別預測的藥）
CATEGORY_MAX_LEVEL = 4


def level_num(lvl: str) -> int:
    m = re.match(r"L(\d)", lvl or "")
    return int(m.group(1)) if m else 9


# 太寬的在地詞（2026-12-02 用戶決定「程式找出所有太寬的詞並收緊」）：
# 一、病原體名稱（…菌、…病毒）不是疾病：「鏈球菌」會把肺炎鏈球菌疫苗新聞連到原適應症寫「鏈球菌感染」的抗生素。
# 二、截斷的上位詞：同一個病的另一個說法包含這個詞、而且多出的不只是「症／病／腦／性」之類字尾字首
#     （「關節炎」「風濕」是「類風濕性關節炎」的截斷，退化性關節炎新聞也會連上；「失智」對「失智症」、「中風」對「腦中風」不算）。
# 太寬的詞照通用大類處理：只連 L1–L4 預測；病原體名稱另不比原適應症。
_TRIVIAL = re.compile(r"^(症|病|症候群|候群|疾病|腦|性|的|型|症狀|變)*$")
BROAD_KEEP = {
    # 程式判為太寬、但就是這個病的通稱（多出的字只是修飾），每筆附理由（2026-12-02 逐條看過）
    "1型糖尿病": "＝第1型糖尿病",
    "中膈缺損": "心臟中膈缺損的通稱，沒有別的中膈缺損病名",
    "冠周炎": "pericoronitis 就是智齒冠周炎",
    "垂體性侏儒症": "＝腦下垂體性侏儒症",
    "會厭炎": "epiglottitis 本身，「急性」只是病程",
    "玻璃體剝離": "vitreous detachment 本身，臨床上幾乎都是後玻璃體剝離",
    "痛風": "gout 本身",
    "皮膚B細胞淋巴瘤": "＝原發性皮膚B細胞淋巴瘤",
    "胃擴張": "gastric dilatation 本身，「急性」只是病程",
    "胸膜間皮瘤": "pleural mesothelioma 本身，幾乎都是惡性",
    "腹膜間皮瘤": "peritoneal mesothelioma 本身，幾乎都是惡性",
    "萎縮性陰道炎": "臨床上即停經後萎縮性陰道炎",
    "血小板無力症": "＝格蘭茲曼氏血小板無力症",
    "躁症": "manic disorder 的通稱（腸躁症由比對時的最長詞優先處理）",
    "過動症": "ADHD 的通稱（膀胱過動症由比對時的最長詞優先處理）",
    "開放性青光眼": "＝隅角開放性青光眼",
    "骨疣": "exostosis 本身",
    "骨髓瘤": "plasma cell myeloma＝多發性骨髓瘤",
    "內翻性乳突瘤": "inverting papilloma 本身，鼻腔是最常見部位",
    "光滑念珠菌": "預測就是光滑念珠菌感染，新聞用菌名指這個感染",
    "猿猴免疫缺乏病毒": "預測就是猿猴免疫缺乏病毒感染",
}


def _longer_than(w: str, w2: str) -> bool:
    """w2 是 w 加上非修飾字的更長說法。中日韓泰文看子字串；拼音文字看整詞序列（「arthritis」在「rheumatoid arthritis」）。"""
    if w2 == w:
        return False
    if SITE.no_space:
        trivial = news_lang.TRIVIAL_NOSPACE.get(SITE.lang, _TRIVIAL) if SITE.lang != "zh" else _TRIVIAL
        return w in w2 and not trivial.match(w2.replace(w, "", 1))
    a, b = w.lower().split(), w2.lower().split()
    for i in range(len(b) - len(a) + 1):
        if b[i:i + len(a)] == a:
            rest = b[:i] + b[i + len(a):]
            return any(t.strip("'’-") not in news_lang.TRIVIAL_WORDS for t in rest)
    return False


def _pathogen(w: str) -> bool:
    if SITE.lang in news_lang.PATHOGEN:
        return bool(news_lang.PATHOGEN[SITE.lang].search(w))
    return bool(news_lang.PATHOGEN_LATIN.search(w.split()[-1] if w.split() else w))


def broad_words(entries: list[dict]) -> dict[str, dict]:
    """回傳 {在地詞: {"kind": "pathogen"|"genus", "reason": …}}。"""
    by_dis: dict[str, set[str]] = {}
    # 人工同義詞表（synonyms.json）的條目是刻意把一個大類跟它的亞型列在一起（diabetes mellitus：diabetes、type 2 diabetes），
    # 裡面的詞不做太寬判定（人工看過）；截斷判定只用在依預測病名產生的詞（Tw 的條目另有 BROAD_KEEP 逐條看過）
    curated = {w for e in entries for w in e.get("manual_terms", [])}
    for e in entries:
        kw = e.get("keywords") if isinstance(e.get("keywords"), dict) else {}
        en = {canon(w) for w in kw.get("en", [])} or {canon(e.get("name", ""))}
        loc = [w for k, v in kw.items() if k != "en" for w in (v or []) if isinstance(w, str)]
        for d in sorted(en):  # 固定順序（set 的順序每次執行不同，會讓理由文字不穩定）
            by_dis.setdefault(d, set()).update(loc)
    keep = BROAD_KEEP if SITE.lang == "zh" else {}
    out = {}
    for d, words in by_dis.items():
        for w in words:
            if w in keep or w in out or w in curated:
                continue
            if _pathogen(w):
                out[w] = {"kind": "pathogen", "reason": "病原體名稱或非疾病詞，不是單一疾病"}
                continue
            longer = sorted(w2 for w2 in words if _longer_than(w, w2))
            if longer:
                out[w] = {"kind": "genus", "reason": f"是「{longer[0]}」（{d}）的截斷說法，範圍比這個病大"}
    return dict(sorted(out.items()))


# 不是疾病的在地詞（2026-12-02）：generate_news_keywords.py 把原適應症全文切開當關鍵字，切出藥物類別、動作片語、器官名，
# 例「抗凝血劑」「解熱鎮痛」「局部麻醉」「泌尿道」「預防及治療…」。這類詞不當新聞關鍵字。
_NON_DISEASE_START = re.compile(r"^(治療|預防|降低|幫助|用以|緩解|或經|目前|適應症|外用|消除)")
_NON_DISEASE_END = re.compile(r"(劑|藥|補給|補充|麻醉|消除|用藥)$")
_NON_DISEASE = {"解熱", "鎮痛", "解熱鎮痛", "消炎鎮痛", "殺菌", "抗多汗", "泌尿道", "腦血管", "賦形劑", "營養劑",
                "醣類補充", "骨轉移", "實體腫瘤", "皮膚疾患", "膽道疾患"}


# 在地詞本身是一般用字、新聞裡多半不是指這個病的（英文「cold」多半是天氣）
AMBIGUOUS = {"en": {"cold", "colds", "a cold"}}


def non_disease(word: str) -> bool:
    if (word or "").strip().lower() in AMBIGUOUS.get(SITE.lang, set()):
        return True
    if SITE.lang != "zh":  # 規則是中文的（原適應症全文切詞只有 Tw 用）
        return False
    w = (word or "").strip()
    return w in _NON_DISEASE or bool(_NON_DISEASE_START.search(w)) or bool(_NON_DISEASE_END.search(w))


def generic_hit(rule: dict, en_name: str) -> bool:
    n = en_name.lower()
    if any(_word(x, n) for x in rule["exclude"]):
        return False
    return any(_word(p, n, rule.get("suffix", False)) for p in rule["include"])


def canon(en: str) -> str:
    """同一個病的英文寫法對齊：拿掉結尾的「 (disease)」（MONDO 名稱慣例），小寫。"""
    return re.sub(r"\s*\(disease\)\s*$", "", (en or "").strip().lower())


def pred_en(name: str) -> str:
    """search-index 的預測名常寫成「中文 (english)」，取括號裡的英文；沒有括號就整串。"""
    m = re.search(r"\(([^()]*(?:\([^()]*\)[^()]*)*)\)\s*$", name)
    return (m.group(1) if m else name).strip().lower()


_CJK = re.compile(r"[\u0e00-\u0e7f\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af\uf900-\ufaff]")


def in_original(word: str, text: str) -> bool:
    """關鍵字出現在原適應症全文裡：中日韓泰文照子字串（至少 2 字），拼音文字整詞、不分大小寫、至少 4 字（同 process_news.local_hit）。
    以前只認原適應症以頓號切開後完全相同的詞，「轉移性黑色素瘤」這類句子裡的病名對不到。"""
    w = (word or "").strip()
    if not w or not text:
        return False
    if _CJK.search(w):
        return len(w) >= 2 and w in text
    return len(w) >= 4 and re.search(r"(?<![A-Za-z0-9])" + re.escape(w) + r"(?![A-Za-z0-9])", text, re.I) is not None


def _load(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def _merge_auto(entries: list[dict], auto: dict[str, list[str]]) -> list[dict]:
    """把預測適應症在地同義詞（synonyms_auto.json）併進關鍵字：已有同一個病（英文名對齊後相同）或已有同一個在地詞的條目就併進去，
    否則新增一個條目。回傳新的 entries（不改原物件）。"""
    # 先還原成沒併同義詞前的樣子（上次併進去的記在 auto_terms／auto_en，新增的條目標 auto_created），
    # 同義詞表刪掉的詞才會真的拿掉
    base = []
    for e in entries:
        if e.get("auto_created"):
            continue
        e = json.loads(json.dumps(e))
        kw = e.get("keywords") if isinstance(e.get("keywords"), dict) else {}
        drop_t, drop_e = set(e.pop("auto_terms", [])), set(e.pop("auto_en", []))
        for k in list(kw):
            kw[k] = [w for w in kw[k] if not (w in drop_t if k != "en" else w in drop_e)]
        base.append(e)
    entries = base
    lk = SITE.local_key
    for en, terms in sorted(auto.items()):
        en = canon(en)
        target = None
        for e in entries:
            kw = e.get("keywords") if isinstance(e.get("keywords"), dict) else {}
            if canon(e.get("name", "")) == en or en in {canon(w) for w in kw.get("en", [])}:
                target = e
                break
        if target is None:
            for e in entries:
                kw = e.get("keywords") if isinstance(e.get("keywords"), dict) else {}
                loc = {w for k, v in kw.items() if k != "en" for w in (v or [])}
                if e.get("name") in terms or loc & set(terms):
                    target = e
                    kw.setdefault("en", [])
                    if en not in [canon(w) for w in kw["en"]]:
                        kw["en"].append(en)
                        e.setdefault("auto_en", []).append(en)
                    break
        if target is None:
            target = {"name": en, "keywords": {"en": [en], lk: []}, "auto_created": True}
            entries.append(target)
        kw = target.setdefault("keywords", {})
        lst = kw.setdefault(lk, [])
        for t in terms:
            if t not in lst:
                lst.append(t)
                if not target.get("auto_created"):
                    target.setdefault("auto_terms", []).append(t)
    return entries


def compute(keywords: dict, index: dict, synonyms: dict, originals: dict | None = None,
            auto: dict[str, list[str]] | None = None) -> dict:
    """回傳新的 keywords dict（重算 indications 的藥物欄位、併入預測適應症同義詞、拿掉沒有藥物的關鍵字）。"""
    syn = synonyms.get("indication_synonyms", {})
    local2keys: dict[str, set[str]] = {}
    for key, locs in syn.items():
        for w in locs:
            local2keys.setdefault(w, set()).add(canon(key.lstrip("_")))

    drugs = []
    for d in index.get("drugs", []):
        preds = [(canon(pred_en(i.get("name", ""))), i.get("name", ""), i.get("level", "")) for i in d.get("indications", [])]
        orig = (originals or {}).get(d["slug"]) or d.get("original", "")
        drugs.append((d["slug"], preds, orig))

    out = []
    for ent in _merge_auto(keywords.get("indications", []), auto or {}):
        kw = ent.get("keywords", {})
        en_words = {canon(w) for w in kw.get("en", []) if isinstance(w, str)} if isinstance(kw, dict) else set()
        local = [w for lang, v in kw.items() if lang != "en" for w in (v or []) if isinstance(w, str)] if isinstance(kw, dict) else []
        name = ent.get("name", "")
        if isinstance(kw, dict) and any(non_disease(w) for w in local):
            ent = json.loads(json.dumps(ent))
            for lang in [x for x in ent["keywords"] if x != "en"]:
                ent["keywords"][lang] = [w for w in ent["keywords"][lang] if not non_disease(w)]
            local = [w for w in local if not non_disease(w)]
        if non_disease(name) and not local:
            continue
        keys = {canon(name.lstrip("_"))} | en_words
        for w in [name] + local:
            keys |= local2keys.get(w, set())
        # 大類鍵（含別名）走整詞規則；別名本身照樣當專指病名比對（預測就叫「heart disease」的也要對到）
        rules = [GENERIC_RULES[k] for k in {GENERIC_ALIAS.get(k, k) for k in keys} if k in GENERIC_RULES]
        exact = {k for k in keys if k not in GENERIC_RULES}

        generic = canon(name) in GENERIC_EN
        if generic and not local:
            continue  # 預測病名就叫「disease」之類：說不出跟哪則新聞有關，不當關鍵字（2026-12-02 Us 一輪 94 則新聞對到）
        related, basis, original = [], {}, []
        for slug, preds, otext in drugs:
            hits = [(disp, lvl) for en, disp, lvl in preds
                    if (en in exact and not (generic and level_num(lvl) > CATEGORY_MAX_LEVEL))
                    or (any(generic_hit(r, en) for r in rules) and level_num(lvl) <= CATEGORY_MAX_LEVEL)]
            if hits:
                related.append(slug)
                basis[slug] = [{"name": disp, "level": lvl} for disp, lvl in hits]
            # 通用大類（癌症、腫瘤、心臟病…）不比原適應症：原適應症常順帶提到（如「癌症化療引起之高尿酸血症」），
            # 會把所有癌症新聞連到 allopurinol 這類藥
            if not rules and not generic and any(in_original(w, otext) for w in [name] + local):
                original.append(slug)
        if not related and not original:
            continue
        e = {k: v for k, v in ent.items() if k not in ("related_drugs", "related_basis", "original_drugs")}
        e["related_drugs"] = related
        e["related_basis"] = basis
        e["original_drugs"] = original
        out.append(e)

    new = dict(keywords)
    new["broad_words"] = broad_words(out)
    new["category_max_level"] = CATEGORY_MAX_LEVEL
    new["indications"] = out
    new["indication_count"] = len(out)
    new["links_note"] = ("related_drugs＝預測適應症對上（related_basis 記是哪個預測）；original_drugs＝原適應症含此詞，"
                         "不是預測。由 scripts/news_links.py 依 search-index.json 重算。")
    return new


def build() -> dict:
    originals = {}
    if DRUGS_FILE.exists():
        for d in _load(DRUGS_FILE).get("drugs", []):
            if d.get("slug"):
                originals[d["slug"]] = d.get("original_indication") or ""
    auto = {}
    if AUTO_FILE.exists():
        auto = {en: v.get("terms", []) for en, v in _load(AUTO_FILE).get("synonyms", {}).items()}
    index = _load(INDEX_FILE)
    return compute(base_keywords(index), index, _load(SYN_FILE) if SYN_FILE.exists() else {}, originals, auto)


def _local_terms(kw, en_too: bool = False) -> list[str]:
    """條目裡屬於本站語言的在地詞（放錯鍵的也收回本站的鍵；不是本站文字的丟掉）。"""
    if not isinstance(kw, dict):
        return []
    out = []
    for k, v in kw.items():
        if k == "en" and not en_too:
            continue
        for w in v or []:
            if isinstance(w, str) and w.strip() and SITE.is_local(w) and w.strip() not in out:
                out.append(w.strip())
    return out


def base_keywords(index: dict) -> dict:
    """keywords.json 的底。Tw（news_lang.BASE_FROM_KEYWORDS）沿用既有條目；其他站由 synonyms.json 重建
    （2026-12-02 量測其他站既有條目的在地詞全部來自 synonyms.json，9 站放錯鍵、12 站是空的）。
    藥物條目：依 search-index 的藥（現行公開頁），沿用舊條目裡本站文字的商品名。"""
    kw = _load(KW_FILES[0]) if KW_FILES[0].exists() else {}
    if SITE.base_from_keywords:
        return kw
    ents = []
    for key, terms in (_load(SYN_FILE) if SYN_FILE.exists() else {}).get("indication_synonyms", {}).items():
        name = key.lstrip("_")
        loc = []
        for t in terms or []:
            t = t.strip() if isinstance(t, str) else ""
            if t and t not in loc:
                loc.append(t)
        ents.append({"name": name, "keywords": {"en": [canon(name)], SITE.local_key: loc}, "manual_terms": list(loc)})
    # 每個預測病名也有一個條目（英文標準名；英文站的新聞直接用得到，其他語言站的在地詞由 synonyms_auto.json 併進來）
    have = {canon(e["name"]) for e in ents} | {w for e in ents for w in e["keywords"]["en"]}
    for d in index.get("drugs", []):
        for i in d.get("indications", []):
            en = canon(pred_en(i.get("name", "")))
            if en and en not in have:
                have.add(en)
                ents.append({"name": en, "keywords": {"en": [en], SITE.local_key: []}})
    old: dict[str, list] = {}
    for d in kw.get("drugs", []) or []:
        if isinstance(d, dict) and d.get("slug"):
            old.setdefault(d["slug"], []).append(d)
    drugs = []
    for d in index.get("drugs", []):
        slug, name = d.get("slug"), d.get("name") or d.get("slug")
        if not slug:
            continue
        prev = old.get(slug) or [{}]
        for p in prev:
            k = p.get("keywords") if isinstance(p.get("keywords"), dict) else {}
            en = [w for w in k.get("en", []) if isinstance(w, str) and w.strip()] or [name.lower()]
            drugs.append({"slug": slug, "name": p.get("name") or name,
                          "keywords": {"en": en, SITE.local_key: _local_terms(k)}, "url": f"/drugs/{slug}/"})
    return {"generated": kw.get("generated", ""), "drug_count": len({x["slug"] for x in drugs}), "drugs": drugs,
            "indications": ents}


def _links(k: dict) -> dict:
    d = {e["name"]: (e.get("keywords"), e.get("related_drugs"), e.get("related_basis"), e.get("original_drugs"),
                     e.get("auto_terms"), e.get("auto_en"), e.get("auto_created"))
         for e in k.get("indications", [])}
    d["\0broad"] = (k.get("broad_words"), k.get("category_max_level"))
    return d


# 規則自我測試：以前出過的誤連不能回來（benign／premalignant／惡性高血壓／惡性高熱／HHV-8 腫瘤／乳癌分型），
# 複合字癌名（rhabdomyosarcoma 等）要對得到
_SELFTEST = [
    ("generic_cancer", "malignant hypertensive renal disease", False),
    ("generic_cancer", "exercise-induced malignant hyperthermia", False),
    ("generic_cancer", "malignant catarrh", False),
    ("generic_cancer", "benign neoplasm of tongue", False),
    ("generic_cancer", "premalignant hematological system disease", False),
    ("generic_cancer", "multiple endocrine neoplasia", False),
    ("generic_cancer", "parameningeal embryonal rhabdomyosarcoma", True),
    ("generic_cancer", "colon mucinous adenocarcinoma", True),
    ("generic_cancer", "plasma cell myeloma", True),
    ("herpes zoster", "human herpesvirus 8-related tumor", False),
    ("menopause", "estrogen-receptor positive breast cancer", False),
    ("menopause", "postmenopausal atrophic vaginitis", False),
]


def check() -> list[str]:
    """gate 用：規則自我測試沒過、或 keywords.json（兩份）跟重算結果不一致，就回傳問題。"""
    errs = [f"news_links 規則自我測試失敗：{g}「{n}」應{'對得到' if want else '對不到'}"
            for g, n, want in _SELFTEST if generic_hit(GENERIC_RULES[g], n) != want]
    # 太寬的詞：以前出過問題的這幾個一定要判為太寬（防規則改鬆）
    if KW_FILES[0].exists() and SITE.base_from_keywords:  # 這幾個詞是 Tw 條目的實例
        bw = broad_words(_load(KW_FILES[0]).get("indications", []))
        for w in ("關節炎", "風濕", "鏈球菌", "乳癌", "肺癌"):
            if any(w in loc for e in _load(KW_FILES[0]).get("indications", [])
                   for k, loc in (e.get("keywords") or {}).items() if k != "en") and w not in bw:
                errs.append(f"news_links 規則自我測試失敗：「{w}」應判為太寬的詞")
    if not KW_FILES[0].exists():
        return errs
    want = _links(build())
    for p in KW_FILES:
        if not p.exists():
            continue
        have = _links(_load(p))
        diff = sorted(set(want) ^ set(have)) + sorted(n for n in set(want) & set(have) if want[n] != have[n])
        if diff:
            errs.append(f"{p.relative_to(ROOT)} 的新聞關鍵字藥物連結跟重算不一致 {len(diff)} 項（例：{diff[:3]}），"
                        f"請跑 python3 scripts/news_links.py")
    return errs


def main(argv: list[str]) -> int:
    if "--check" in argv:
        errs = check()
        for e in errs:
            print("✗", e)
        print("✓ 新聞關鍵字藥物連結一致" if not errs else "")
        return 1 if errs else 0
    new = build()
    for p in KW_FILES:
        if p.exists() or p == KW_FILES[0]:
            p.write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    n_rel = sum(1 for e in new["indications"] if e["related_drugs"])
    n_org = sum(1 for e in new["indications"] if e["original_drugs"])
    print(f"✓ 新聞關鍵字 {len(new['indications'])} 個（有預測藥物 {n_rel}、有原適應症藥物 {n_org}）")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
