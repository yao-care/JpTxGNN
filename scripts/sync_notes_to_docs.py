#!/usr/bin/env python3
"""Sync notes from data/notes/ to docs/_drugs/ for Jekyll.

This script reads pharmacist notes and creates Jekyll-compatible drug pages
with proper front matter for the documentation site.

Localization: UI strings come from LANG_BY_PROJECT + STRINGS; the evidence-tier
parent titles are read from the station's own docs/evidence-{high,medium,low}.md
so the front matter always matches an existing Jekyll parent page.

Usage:
    uv run python scripts/sync_notes_to_docs.py
"""

import os
import json
import re
from pathlib import Path


LANG_BY_PROJECT = {
    "ARTxGNN": "es", "AuTxGNN": "en", "BrTxGNN": "pt", "CaTxGNN": "en",
    "CHTxGNN": "de", "COTxGNN": "es", "DETxGNN": "de", "DkTxGNN": "da",
    "ESTxGNN": "es", "EuTxGNN": "en", "FITxGNN": "fi", "FRTxGNN": "fr",
    "HkTxGNN": "zh", "InTxGNN": "en", "ITTxGNN": "it", "JpTxGNN": "ja",
    "KrTxGNN": "ko", "MyTxGNN": "ms", "NlTxGNN": "nl", "NOTxGNN": "no",
    "NZTxGNN": "en", "PhTxGNN": "en", "SATxGNN": "ar", "SETxGNN": "sv",
    "SgTxGNN": "en", "ThTxGNN": "th", "TwTxGNN": "zh", "UkTxGNN": "en",
    "UsTxGNN": "en", "ZaTxGNN": "en",
}

STRINGS = {
    "en": {"evidence": "Evidence Level", "indications": "Predicted Indications",
           "unit": "", "toc": "Table of Contents", "report": "Pharmacist Assessment Report"},
    "zh": {"evidence": "證據等級", "indications": "預測適應症",
           "unit": "個", "toc": "目錄", "report": "藥師評估報告"},
    "es": {"evidence": "Nivel de evidencia", "indications": "Indicaciones predichas",
           "unit": "", "toc": "Índice", "report": "Informe de evaluación farmacéutica"},
    "pt": {"evidence": "Nível de evidência", "indications": "Indicações previstas",
           "unit": "", "toc": "Índice", "report": "Relatório de avaliação farmacêutica"},
    "de": {"evidence": "Evidenzniveau", "indications": "Vorhergesagte Indikationen",
           "unit": "", "toc": "Inhaltsverzeichnis", "report": "Pharmazeutischer Bewertungsbericht"},
    "da": {"evidence": "Evidensniveau", "indications": "Forudsagte indikationer",
           "unit": "stk.", "toc": "Indholdsfortegnelse", "report": "Farmaceutens vurderingsrapport"},
    "fi": {"evidence": "Näytön taso", "indications": "Ennustetut käyttöaiheet",
           "unit": "kpl", "toc": "Sisällysluettelo", "report": "Farmaseutin arviointiraportti"},
    "fr": {"evidence": "Niveau de preuve", "indications": "Indications prédites",
           "unit": "", "toc": "Table des matières", "report": "Rapport d'évaluation pharmaceutique"},
    "it": {"evidence": "Livello di evidenza", "indications": "Indicazioni previste",
           "unit": "", "toc": "Indice", "report": "Relazione di valutazione farmaceutica"},
    "ja": {"evidence": "エビデンスレベル", "indications": "予測適応症",
           "unit": "件", "toc": "目次", "report": "薬剤師評価レポート"},
    "ko": {"evidence": "근거 수준", "indications": "예측 적응증",
           "unit": "건", "toc": "목차", "report": "약사 평가 보고서"},
    "ms": {"evidence": "Tahap bukti", "indications": "Indikasi diramal",
           "unit": "", "toc": "Isi kandungan", "report": "Laporan penilaian ahli farmasi"},
    "nl": {"evidence": "Bewijsniveau", "indications": "Voorspelde indicaties",
           "unit": "", "toc": "Inhoudsopgave", "report": "Farmaceutisch beoordelingsrapport"},
    "no": {"evidence": "Evidensnivå", "indications": "Predikerte indikasjoner",
           "unit": "stk.", "toc": "Innholdsfortegnelse", "report": "Farmasøytens vurderingsrapport"},
    "sv": {"evidence": "Evidensnivå", "indications": "Förutsagda indikationer",
           "unit": "st", "toc": "Innehållsförteckning", "report": "Apotekarens bedömningsrapport"},
    "ar": {"evidence": "مستوى الأدلة", "indications": "دواعي الاستعمال المتوقعة",
           "unit": "", "toc": "جدول المحتويات", "report": "تقرير التقييم الصيدلاني"},
    "th": {"evidence": "ระดับหลักฐาน", "indications": "ข้อบ่งใช้ที่คาดการณ์",
           "unit": "รายการ", "toc": "สารบัญ", "report": "รายงานการประเมินโดยเภสัชกร"},
}

DISCLAIMERS = {
    "en": "\n## Disclaimer\n\nThis content is for research purposes only and does not constitute medical advice.\nClinical validation is required before any clinical application.\n",
    "zh": "\n## 免責聲明\n\n本內容僅供研究參考，不構成醫療建議。\n所有老藥新用預測結果需經過臨床驗證才能應用。\n",
    "es": "\n## Descargo de responsabilidad\n\nEste contenido es solo con fines de investigación y no constituye asesoramiento médico.\nSe requiere validación clínica antes de cualquier aplicación clínica.\n",
    "pt": "\n## Aviso de isenção de responsabilidade\n\nEste conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.\nÉ necessária validação clínica antes de qualquer aplicação clínica.\n",
    "de": "\n## Haftungsausschluss\n\nDiese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.\nVor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.\n",
    "da": "\n## Ansvarsfraskrivelse\n\nDette indhold er kun til forskningsformål og udgør ikke medicinsk rådgivning.\nKlinisk validering er påkrævet før enhver klinisk anvendelse.\n",
    "fi": "\n## Vastuuvapauslauseke\n\nTämä sisältö on tarkoitettu ainoastaan tutkimuskäyttöön eikä se ole lääketieteellistä neuvontaa.\nKliininen validointi vaaditaan ennen kliinistä käyttöä.\n",
    "fr": "\n## Avertissement\n\nCe contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.\nUne validation clinique est requise avant toute application clinique.\n",
    "it": "\n## Avvertenza\n\nQuesto contenuto è solo a scopo di ricerca e non costituisce un parere medico.\nÈ necessaria una validazione clinica prima di qualsiasi applicazione clinica.\n",
    "ja": "\n## 免責事項\n\n本コンテンツは研究目的のみであり、医療アドバイスを構成するものではありません。\n臨床応用の前に臨床的検証が必要です。\n",
    "ko": "\n## 면책 조항\n\n본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.\n임상 적용 전에 임상적 검증이 필요합니다.\n",
    "ms": "\n## Penafian\n\nKandungan ini adalah untuk tujuan penyelidikan sahaja dan bukan nasihat perubatan.\nPengesahan klinikal diperlukan sebelum sebarang aplikasi klinikal.\n",
    "nl": "\n## Disclaimer\n\nDeze inhoud is uitsluitend bedoeld voor onderzoeksdoeleinden en vormt geen medisch advies.\nKlinische validatie is vereist vóór elke klinische toepassing.\n",
    "no": "\n## Ansvarsfraskrivelse\n\nDette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.\nKlinisk validering kreves før enhver klinisk anvendelse.\n",
    "sv": "\n## Ansvarsfriskrivning\n\nDetta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.\nKlinisk validering krävs före klinisk tillämpning.\n",
    "ar": "\n## إخلاء المسؤولية\n\nهذا المحتوى لأغراض البحث فقط ولا يشكل نصيحة طبية.\nيلزم التحقق السريري قبل أي تطبيق سريري.\n",
    "th": "\n## ข้อจำกัดความรับผิดชอบ\n\nเนื้อหานี้จัดทำขึ้นเพื่อการวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์\nจำเป็นต้องมีการตรวจสอบทางคลินิกก่อนนำไปใช้ทางคลินิก\n",
}

# Localized "evidence level" row labels used inside pharmacist reports.
EVIDENCE_LABELS = [s["evidence"] for s in STRINGS.values()] + [
    "Evidence Level", "Evidence level", "Nivel de Evidencia", "Evidenzlevel",
]
_LABEL_RE = re.compile(
    r"\|\s*(?:%s)\s*\|\s*(L[1-5])\s*\|" % "|".join(re.escape(x) for x in sorted(set(EVIDENCE_LABELS))),
    re.IGNORECASE,
)
# Language-agnostic fallback: any two-cell row whose second cell is just L1-L5.
_ROW_RE = re.compile(r"^\|[^|\n]{1,40}\|\s*(L[1-5])\s*\|", re.M)


def get_lang(base_dir: Path) -> str:
    return LANG_BY_PROJECT.get(base_dir.name, "en")


def extract_evidence_level(content: str) -> str:
    """Extract evidence level from note content, in any supported language."""
    match = _LABEL_RE.search(content) or _ROW_RE.search(content)
    if match:
        return match.group(1).upper()
    return "L5"


def extract_indication_count(content: str, bundle_path: Path) -> int:
    """Extract indication count from bundle or content."""
    if bundle_path.exists():
        try:
            with open(bundle_path) as f:
                bundle = json.load(f)
                if "drug" in bundle and "predicted_indications" in bundle["drug"]:
                    # 2026-10-22：與 predicted_indications 欄同口徑（排除已知用途後的前 10 名），標題數字才不會和欄位不一致
                    drug = bundle["drug"]
                    names = [p.get("disease_name", "").strip() for p in drug["predicted_indications"] if p.get("disease_name")][:10]
                    kfp = bundle_path.parents[3].parent / ".claude" / "known_use_filter.py"
                    if names and kfp.exists():
                        global _KNOWN_USE_FILTER
                        if "_KNOWN_USE_FILTER" not in globals() or _KNOWN_USE_FILTER is None:
                            import importlib.util
                            kspec = importlib.util.spec_from_file_location("known_use_filter", kfp)
                            _KNOWN_USE_FILTER = importlib.util.module_from_spec(kspec); kspec.loader.exec_module(_KNOWN_USE_FILTER)
                        names = _KNOWN_USE_FILTER.kept_predictions(bundle_path.parents[3], bundle)  # 含 0.99 門檻
                    return len(names)
        except (OSError, json.JSONDecodeError) as e:  # 2026-11-20：以前靜默回 0，讀壞的證據包會被當成沒有預測
            raise SystemExit(f"✗ 證據包讀不到：{bundle_path}（{e}）")
    return 0


def extra_front_matter(bundle_path: Path, evidence_level: str, indication_count: int, content: str = "") -> str:
    """2026-10-16：新文獻監測欄位（monitor_inn／predicted_indications，與 .claude/add_monitor_fields.py 同口徑），
    以及無新預測（證據包空且 L5）頁的 noindex／sitemap: false（與 .claude/url_cleanup_20261016.py 同口徑）。"""
    lines = []
    bundle = None
    if bundle_path.exists():
        try:
            with open(bundle_path, encoding="utf-8") as f:
                bundle = json.load(f)
        except (OSError, json.JSONDecodeError) as e:  # 2026-11-20：以前靜默當成沒有證據包，頁面會被改成 noindex
            raise SystemExit(f"✗ 證據包讀不到：{bundle_path}（{e}）")
    drug = (bundle or {}).get("drug") or {}
    names = [p.get("disease_name", "").strip() for p in (drug.get("predicted_indications") or [])]
    names = [n for n in names if n][:10]
    # 監測（PubMed／ClinicalTrials.gov）用 DL 的英文藥名；證據包藥名是當地語言或鹽類全名時（metadata.dl_drug_name，2026-11-16）
    inn = (((bundle or {}).get("metadata") or {}).get("dl_drug_name") or drug.get("inn") or drug.get("name") or "").strip()
    kfp = bundle_path.parents[3].parent / ".claude" / "known_use_filter.py"  # N-01：監測不追已知用途的子型／上位詞
    if names and kfp.exists():
        global _KNOWN_USE_FILTER
        if "_KNOWN_USE_FILTER" not in globals() or _KNOWN_USE_FILTER is None:
            import importlib.util
            kspec = importlib.util.spec_from_file_location("known_use_filter", kfp)
            _KNOWN_USE_FILTER = importlib.util.module_from_spec(kspec); kspec.loader.exec_module(_KNOWN_USE_FILTER)
        mon = _KNOWN_USE_FILTER.kept_predictions(bundle_path.parents[3], bundle)  # 2026-10-22：含 0.99 門檻
    else:
        mon = names
    if drug.get("drugbank_id"):  # FHIR（sync_fhir_levels.py）靠它把 MedicationKnowledge 對到頁面；以前 sync 重寫時會丟掉（2026-11-16）
        lines.append(f"drugbank_id: {drug['drugbank_id']}")
    if mon and inn:
        lines.append(f"monitor_inn: {json.dumps(inn, ensure_ascii=False)}")
        lines.append(f"predicted_indications: {json.dumps(mon, ensure_ascii=False)}")
    keep = set()
    kf = bundle_path.parents[3] / "docs" / "_data" / "keep_indexed.json"  # S-06：例外清單
    if kf.exists():
        keep = set(json.loads(kf.read_text(encoding="utf-8")).get("pages", []))
    # 2026-10-22：新判斷（0.99 門檻＋排除已知用途後無新預測、L5、本文無 NCT／PMID）會改變收錄範圍，
    # 用戶決定前預設關閉（SYNC_NOINDEX_099=1 才啟用），維持原本「證據包沒有預測且 L5」的判斷
    if os.environ.get("SYNC_NOINDEX_099") == "1":
        cites = re.search(r"NCT\d{8}|pubmed\.ncbi\.nlm\.nih\.gov/\d+", content or "")
        no_new = not mon and not cites
    else:
        no_new = not names
    if bundle is not None and no_new and evidence_level == "L5" and bundle_path.parent.name not in keep:
        lines += ["noindex: true", "sitemap: false"]
    return "".join(l + "\n" for l in lines)


def finalize_front_matter(page_path: Path, full_content: str, base_dir: Path) -> str:
    """2026-10-16：補 description（在地語言，見 .claude/drug_meta_description.py）與 last_modified_at
    （內文沒變就沿用原日期，有變才改成今天；sitemap lastmod 與 JSON-LD dateModified 讀它）。"""
    import datetime, importlib.util
    m = re.match(r"---\n(.*?)\n---\n", full_content, re.S)
    if not m:
        return full_content
    fm, body = m.group(1), full_content[m.end():]
    lines = fm.split("\n")
    old_date = None
    if page_path.exists():
        old = page_path.read_text(encoding="utf-8")
        om = re.match(r"(?:\ufeff)?---\r?\n(.*?)\r?\n---\r?\n", old, re.S)
        if om and old[om.end():].replace("\r\n", "\n") == body:
            d = re.search(r"^last_modified_at:\s*(\S+)", om.group(1), re.M)
            old_date = d.group(1) if d else None
    lines.append(f"last_modified_at: {old_date or datetime.date.today().isoformat()}")
    helper = base_dir.parent / ".claude" / "drug_meta_description.py"
    if helper.exists() and not re.search(r"^noindex:\s*true", fm, re.M):
        spec = importlib.util.spec_from_file_location("drug_meta_description", helper)
        dm = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(dm)
        title = (re.search(r"^title:\s*(.+)$", fm, re.M) or [None, page_path.stem])[1].strip()
        lv = (re.search(r"^evidence_level:\s*(L[1-5])", fm, re.M) or [None, ""])[1]
        rows = dm.summary_rows(body)
        kd = re.search(r"<!-- description: (.+?) -->", body)
        if kd:  # 已知用途頁：description 由報告本身提供（不得寫「預測新適應症」）
            lines.append("description: " + json.dumps(kd.group(1).strip()[:200], ensure_ascii=False))
        elif rows and lv:
            orig, pred = (dm.clean(rows[0][1], 70) if rows[0][1] else ""), dm.clean(rows[1][1], 70)
            if pred and pred not in ("無", "None", "-", "なし"):
                desc = dm.render(dm.T.get(dm.site_lang(base_dir), dm.T["en"]), title, pred, lv, orig)
                lines.append("description: " + json.dumps(desc[:199] + ("…" if len(desc) > 200 else ""), ensure_ascii=False))
    bh = base_dir.parent / ".claude" / "apply_brand_names.py"
    if bh.exists():  # 2026-10-17：成分頁的「日本の主な販売名」區塊（docs/_data/brand_names.json，有才加）
        bspec = importlib.util.spec_from_file_location("apply_brand_names", bh)
        ab = importlib.util.module_from_spec(bspec)
        bspec.loader.exec_module(ab)
        body = ab.insert_block(body, ab.brand_block(base_dir, page_path.stem))
    return "---\n" + "\n".join(lines) + "\n---\n" + body


def get_parent_titles(base_dir: Path) -> dict:
    """Map evidence level -> Jekyll parent page title, read from the site's own pages.

    Each station's docs/evidence-{high,medium,low}.md already carries a localized
    title; the level ranges in that title (e.g. "(L3-L4)") decide the buckets, so
    stations with a non-standard split are handled correctly.
    """
    docs = base_dir / "docs"
    defaults = {"high": ["L1", "L2"], "medium": ["L3", "L4"], "low": ["L5"]}
    titles, ranges = {}, {}
    for key, fname in (("high", "evidence-high.md"), ("medium", "evidence-medium.md"), ("low", "evidence-low.md")):
        path = docs / fname
        if not path.exists():
            continue
        m = re.search(r"^title:\s*(.+?)\s*$", path.read_text(encoding="utf-8"), re.M)
        if not m:
            continue
        title = m.group(1).strip().strip('"').strip("'")
        titles[key] = title
        found = re.findall(r"L([1-5])", title)
        if found:
            lo, hi = int(found[0]), int(found[-1])
            ranges[key] = [f"L{n}" for n in range(lo, hi + 1)]

    level_map = {}
    for key in ("high", "medium", "low"):
        if key not in titles:
            continue
        for lvl in ranges.get(key, defaults[key]):
            level_map.setdefault(lvl, titles[key])
    # Any level the site does not declare falls back to the default bucket.
    for key, levels in defaults.items():
        for lvl in levels:
            if lvl not in level_map and key in titles:
                level_map[lvl] = titles[key]
    return level_map



def demote_body_h1(md: str) -> str:
    """頁首 `# 藥名` + `{: .fs-9 }` 是全頁唯一 h1；筆記內文的 `# 標題` 降為 h2，掛 .text-alpha 保持 h1 外觀。
    （2026-10-27：線上部署檢查 h1-single 規則報藥物頁有 2 個 <h1>。）"""
    out, fence = [], False
    for line in md.split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if not fence and line.startswith("# "):
            out.append("#" + line)
            out.append("{: .text-alpha }")
            continue
        out.append(line)
    return "\n".join(out)


def sync_notes_to_docs():
    """Main sync function."""
    base_dir = Path(__file__).parent.parent
    lang = get_lang(base_dir)
    t = STRINGS.get(lang, STRINGS["en"])
    disclaimer = DISCLAIMERS.get(lang, DISCLAIMERS["en"])
    parent_titles = get_parent_titles(base_dir)
    _ku = base_dir / "docs" / "known-uses.md"  # 2026-10-22：已知用途頁的導覽父頁（pm：不放 L5 底下）
    _m = re.search(r"^title:\s*(.+?)\s*$", _ku.read_text(encoding="utf-8"), re.M) if _ku.exists() else None
    known_title = _m.group(1).strip().strip('"').strip("'") if _m else None

    notes_dir = base_dir / "data" / "notes"
    bundles_dir = base_dir / "data" / "bundles"
    docs_drugs_dir = base_dir / "docs" / "_drugs"
    docs_drugs_dir.mkdir(parents=True, exist_ok=True)

    drug_dirs = sorted([d for d in notes_dir.iterdir() if d.is_dir()])
    # 2026-10-21：SYNC_ONLY="a,b" 只重寫這些藥的頁面（其餘頁面有直接在 docs 上的修正，不可被 notes 覆蓋）
    only = {x for x in os.environ.get("SYNC_ONLY", "").split(",") if x}
    print(f"Found {len(drug_dirs)} drug directories (lang={lang})")

    synced = 0
    synced_names = []
    errors = []
    missing_parent = set()

    for i, drug_dir in enumerate(drug_dirs, 1):
        drug_name = drug_dir.name
        notes_path = drug_dir / "drug_pharmacist_notes.md"
        if only and drug_name not in only:
            continue

        if not notes_path.exists():
            errors.append(f"{drug_name}: notes not found")
            continue

        content = notes_path.read_text(encoding="utf-8")
        if not content.strip():
            errors.append(f"{drug_name}: notes file is empty")
            continue

        # 2026-10-17：以「產品名＋劑量」（含片假名／全形字）為名的筆記不產生藥物頁（用戶決定 U-03，網址應為成分名）
        if re.search(r"[\u30a0-\u30ff\uff00-\uffef]", drug_name):
            continue
        # 2026-10-22：已知用途頁（全部預測都是已知用途，用戶決定保持可收錄）：不顯示 L1–L5、預測數 0、不套 L5 noindex
        known_page = "<!-- known-uses-page -->" in content
        evidence_level = "N/A" if known_page else extract_evidence_level(content)
        bundle_path = bundles_dir / drug_name / "drug_bundle.json"
        indication_count = 0 if known_page else extract_indication_count(content, bundle_path)
        parent = (known_title or parent_titles.get("L5")) if known_page else parent_titles.get(evidence_level)
        if parent is None:
            missing_parent.add(evidence_level)
            parent = evidence_level

        title = drug_name.replace("_", " ").title()

        front_matter = f"""---
layout: default
title: {title}
parent: {parent}
nav_order: {i + 10}
evidence_level: {evidence_level}
indication_count: {indication_count}
{extra_front_matter(bundle_path, evidence_level, indication_count, content)}---

# {title}
{{: .fs-9 }}

{t['evidence']}: **{evidence_level}** | {t['indications']}: **{indication_count}** {t['unit']}
{{: .fs-6 .fw-300 }}

---

## {t['toc']}
{{: .no_toc .text-delta }}

1. TOC
{{:toc}}

---

<div id="pharmacist" markdown="1">

## {t['report']}

</div>

"""

        full_content = front_matter + demote_body_h1(content) + disclaimer + "\n---\n\n"
        # 2026-11-24：舊頁的程式許可證區塊（<!-- licenses:begin/end -->）移植到新頁，notes 裡模型寫的許可證表不得蓋回
        # （規則見 scripts/sync_license_tables.py carry_block；比照 HkTxGNN／SgTxGNN）
        _page = docs_drugs_dir / f"{drug_name}.md"
        if _page.exists():
            import importlib.util as _ilu_s
            _sp = _ilu_s.spec_from_file_location("sync_license_tables", Path(__file__).resolve().parent / "sync_license_tables.py")
            _slt = _ilu_s.module_from_spec(_sp)
            _sp.loader.exec_module(_slt)
            full_content = _slt.carry_block(_page.read_text(encoding="utf-8"), full_content, drug_name)
        full_content = finalize_front_matter(docs_drugs_dir / f"{drug_name}.md", full_content, base_dir)
        (docs_drugs_dir / f"{drug_name}.md").write_text(full_content, encoding="utf-8")
        synced += 1
        synced_names.append(drug_name)

    print(f"\n{'='*60}")
    print(f"Synced: {synced} drugs")
    # 2026-10-28：事實層（主預測、分數、原適應症、市場狀態、H1、description）一律由程式產生，
    # notes 裡模型寫的舊事實不得蓋回頁面 → 寫完的頁交給母目錄的 factlayer 處理（沒有母目錄就略過並警告）
    fl = base_dir.parent / ".claude" / "factlayer_20261028.py"
    if synced_names and fl.exists():
        import subprocess, sys as _sys
        pages = ",".join(f"{base_dir.name}:{n}" for n in synced_names)
        r = subprocess.run([_sys.executable, str(fl), "--apply", "--any-scope", "--pages", pages],
                           cwd=base_dir.parent, capture_output=True, text=True)
        print("factlayer:", (r.stdout.strip().splitlines() or [""])[-1][:200])
        if r.returncode != 0:
            print("WARNING: factlayer 失敗：", r.stderr[-300:])
    elif synced_names:
        print("WARNING: 找不到 ../.claude/factlayer_20261028.py，頁面事實層未套用（不要在母目錄外單獨跑 sync）")
    # 2026-11-12 本站查核機制：notes 是查核前的文字，寫完的頁一律重套 docs/_data/drug_reviews.json
    # （被蓋回的錯句依紀錄再更正、查核框與查核紀錄表補回；說明見 scripts/apply_drug_reviews.py）
    if synced_names:
        import sys as _sys2
        _sys2.path.insert(0, str(Path(__file__).resolve().parent))
        # 2026-11-24：市場段落的許可證表依證據包重排成程式表（新頁、或舊頁沒有程式區塊時；scripts/sync_license_tables.py）
        import sync_license_tables as _slt2
        print(f"程式許可證表：{len(_slt2.run(set(synced_names)))} 頁")
        import apply_drug_reviews as _adr
        _probs, _chg = _adr.run(only={f"{n}.md" for n in synced_names})
        print(f"查核紀錄重套：{len(_chg)} 頁、問題 {len(_probs)} 項")
        for _p in _probs[:20]:
            print("  ✗", _p)
        # 2026-12-01（用戶：不能每次重產後都靠 AI 去驗證）：重寫頁面後自動補「作用機轉不可得」句的附出處紀錄、
        # 把沒有本藥機轉內容的節錄改用 ChEMBL（scripts/build_mechanism_reviews.py 的 auto_after_regen），再重套紀錄。
        # 查不到來源的頁列進待查、缺翻譯或連不上 API 時印 ✗，gate（check_seo_docs.py）會擋，不會靜默放行。
        try:
            import build_mechanism_reviews as _bmr
            _mp = _bmr.auto_after_regen([n for n in synced_names])
        except Exception as _e:
            _mp = [f"作用機轉自動步驟失敗：{_e}"]
        for _p in _mp[:20]:
            print("  ✗", _p)
        _probs, _chg = _adr.run(only={f"{n}.md" for n in synced_names})
        print(f"作用機轉紀錄後重套：{len(_chg)} 頁、問題 {len(_probs)} 項")
    print(f"Errors: {len(errors)}")
    if missing_parent:
        print(f"WARNING: no parent page for levels: {sorted(missing_parent)}")
    if errors:
        print("\nErrors:")
        for err in errors[:20]:
            print(f"  - {err}")

    level_counts = {"L1": 0, "L2": 0, "L3": 0, "L4": 0, "L5": 0}
    for drug_file in docs_drugs_dir.glob("*.md"):
        match = re.search(r"evidence_level:\s*(L[1-5])", drug_file.read_text(encoding="utf-8"))
        if match:
            level_counts[match.group(1)] += 1
    print(f"\n{'='*60}")
    print("Evidence Level Distribution:")
    for level, count in sorted(level_counts.items()):
        print(f"  {level}: {count}")


if __name__ == "__main__":
    sync_notes_to_docs()
