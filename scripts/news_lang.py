#!/usr/bin/env python3
"""新聞比對的語言與地區設定（2026-12-02 起，news_links.py、build_news_synonyms.py、fetchers/google_search.py 共用）。

各站同一份程式、依站名（repo 目錄名）取本站設定：
- lang：網站語言；local_key：keywords.json 裡在地關鍵字放的鍵（英文站放 "local"，"en" 只放預測適應症的英文標準名，
  免得同義詞變成預測比對鍵）；
- hl／gl／ceid：Google News 搜尋 RSS 的語言與地區（跟本站 google_rss.py 相同）；
- lang_name：產生同義詞時告訴 claude CLI 的語言與地區；
- base_from_keywords：True＝沿用 keywords.json 既有條目當底（Tw，條目含原適應症切出的在地詞）；
  False＝每次由 synonyms.json（人工）＋ synonyms_auto.json 重建（2026-12-02 量測其他站的條目都只來自 synonyms.json，
  而且 9 站的在地詞放錯鍵、12 站是空的）。
"""
from __future__ import annotations

import re
from pathlib import Path

SITES = {
    "ARTxGNN": ("es", "es", "es", "AR", "AR:es", "Spanish as used in Argentina"),
    "AuTxGNN": ("en", "local", "en-AU", "AU", "AU:en", "English as used in Australia"),
    "BrTxGNN": ("pt", "pt", "pt-BR", "BR", "BR:pt-419", "Brazilian Portuguese"),
    "CHTxGNN": ("de", "de", "de", "CH", "CH:de", "German as used in Switzerland"),
    "COTxGNN": ("es", "es", "es", "CO", "CO:es", "Spanish as used in Colombia"),
    "CaTxGNN": ("en", "local", "en-CA", "CA", "CA:en", "English as used in Canada"),
    "DETxGNN": ("de", "de", "de", "DE", "DE:de", "German as used in Germany"),
    "DkTxGNN": ("da", "da", "da", "DK", "DK:da", "Danish"),
    "ESTxGNN": ("es", "es", "es", "ES", "ES:es", "Spanish as used in Spain"),
    "EuTxGNN": ("en", "local", "en-GB", "GB", "GB:en", "English as used in Europe"),
    "FITxGNN": ("fi", "fi", "fi", "FI", "FI:fi", "Finnish"),
    "FRTxGNN": ("fr", "fr", "fr", "FR", "FR:fr", "French as used in France"),
    "HkTxGNN": ("zh", "zh", "zh-HK", "HK", "HK:zh-Hant", "繁體中文（香港用語）"),
    "ITTxGNN": ("it", "it", "it", "IT", "IT:it", "Italian"),
    "InTxGNN": ("en", "local", "en-IN", "IN", "IN:en", "English as used in India"),
    "JpTxGNN": ("ja", "ja", "ja", "JP", "JP:ja", "Japanese"),
    "KrTxGNN": ("ko", "ko", "ko", "KR", "KR:ko", "Korean"),
    "MyTxGNN": ("ms", "ms", "ms", "MY", "MY:ms", "Malay as used in Malaysia"),
    "NOTxGNN": ("no", "no", "no", "NO", "NO:no", "Norwegian (Bokmål)"),
    "NZTxGNN": ("en", "local", "en", "NZ", "NZ:en", "English as used in New Zealand"),
    "NlTxGNN": ("nl", "nl", "nl", "NL", "NL:nl", "Dutch"),
    "PhTxGNN": ("en", "local", "en-PH", "PH", "PH:en", "English and Filipino as used in Philippine news"),
    "SATxGNN": ("ar", "ar", "ar", "SA", "SA:ar", "Arabic as used in Saudi Arabia"),
    "SETxGNN": ("sv", "sv", "sv", "SE", "SE:sv", "Swedish"),
    "SgTxGNN": ("en", "local", "en-SG", "SG", "SG:en", "English as used in Singapore"),
    "ThTxGNN": ("th", "th", "th", "TH", "TH:th", "Thai"),
    "TwTxGNN": ("zh", "zh", "zh-TW", "TW", "TW:zh-Hant", "繁體中文（台灣用語）"),
    "UkTxGNN": ("en", "local", "en-GB", "GB", "GB:en", "British English"),
    "UsTxGNN": ("en", "local", "en-US", "US", "US:en", "American English"),
    "ZaTxGNN": ("en", "local", "en-ZA", "ZA", "ZA:en", "English as used in South Africa"),
}
BASE_FROM_KEYWORDS = {"TwTxGNN"}

LATIN = re.compile(r"[A-Za-zÀ-ɏ]")
SCRIPTS = {
    "zh": re.compile(r"[㐀-鿿]"),
    "ja": re.compile(r"[぀-ヿ㐀-鿿]"),
    "ko": re.compile(r"[가-힯]"),
    "th": re.compile(r"[฀-๿]"),
    "ar": re.compile(r"[؀-ۿ]"),
}
# 不以空白分詞、比對用子字串的文字（同 process_news._NO_SPACE_SCRIPT）
NO_SPACE = {"zh", "ja", "ko", "th"}

# 太寬的詞（news_links.broad_words）：病原體名稱、截斷上位詞判定時可忽略的修飾
PATHOGEN = {
    "zh": re.compile(r"(菌|病毒)$"),
    "ja": re.compile(r"(菌|ウイルス)$"),
    "ko": re.compile(r"(균|바이러스)$"),
    "th": re.compile(r"^เชื้อ"),
    "ar": re.compile(r"^(فيروس|بكتيريا|جرثومة)"),
}
PATHOGEN_LATIN = re.compile(r"(virus|viren|bacteri\w*|bakteri\w*|coccus|cocci|kokken|bacillus|bazillus|mycobacterium)$", re.I)
TRIVIAL_NOSPACE = {
    "zh": re.compile(r"^(症|病|症候群|候群|疾病|腦|性|的|型|症狀|變)*$"),
    "ja": re.compile(r"^(症|病|症候群|疾患|性|の|型)*$"),
    "ko": re.compile(r"^(증|병|증후군|질환|성)*$"),
    "th": re.compile(r"^(โรค|ภาวะ|กลุ่มอาการ)*$"),
}
# 拼音文字：截斷判定時多出的字全在這裡就不算更窄（「X disease」對「X」不算）
TRIVIAL_WORDS = {
    "disease", "disorder", "syndrome", "condition", "the", "of", "a",
    "enfermedad", "trastorno", "síndrome", "de", "del", "la", "el", "los", "las",
    "doença", "transtorno", "síndrome", "da", "do", "das", "dos",
    "krankheit", "erkrankung", "syndrom", "störung", "die", "der", "des",
    "maladie", "trouble", "syndrome", "du", "le", "les",
    "malattia", "disturbo", "sindrome", "di", "della", "dello", "il",
    "ziekte", "aandoening", "syndroom", "van", "het",
    "sygdom", "sykdom", "sjukdom", "lidelse", "syndromet",
    "tauti", "sairaus", "oireyhtymä",
    "penyakit", "sindrom",
    "مرض", "داء", "متلازمة",
}


class Site:
    def __init__(self, project: str):
        lang, local, hl, gl, ceid, name = SITES.get(project, SITES["TwTxGNN"])
        self.project, self.lang, self.local_key, self.lang_name = project, lang, local, name
        self.hl, self.gl, self.ceid = hl, gl, ceid
        self.base_from_keywords = project in BASE_FROM_KEYWORDS
        self.script = SCRIPTS.get(lang, LATIN)
        self.no_space = lang in NO_SPACE

    def search_url(self) -> str:
        return "https://news.google.com/rss/search?q={q}&hl=" + self.hl + "&gl=" + self.gl + "&ceid=" + self.ceid

    def is_local(self, w: str) -> bool:
        return bool(self.script.search(w or ""))

    def min_len(self) -> int:
        return 2 if self.no_space else 4


def site_for(root: Path) -> Site:
    return Site(Path(root).resolve().name)
