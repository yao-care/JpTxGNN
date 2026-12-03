#!/usr/bin/env python3
"""
新聞處理腳本

功能：
1. 讀取所有 data/news/*.json 來源檔案
2. 載入 keywords.json 進行關鍵字匹配
3. 跨站去重（相似標題合併來源）
4. 輸出 matched_news.json
5. 產生 docs/_news/*.md 頁面
"""

import hashlib
import json
import re
from datetime import datetime, timezone, timedelta
from difflib import SequenceMatcher
from email.utils import parsedate_to_datetime
from pathlib import Path

# 專案根目錄
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "news"
DOCS_DIR = PROJECT_ROOT / "docs"
NEWS_COLLECTION_DIR = DOCS_DIR / "_news"

# 設定
SIMILARITY_THRESHOLD = 0.8  # 標題相似度閾值
TIME_WINDOW_HOURS = 24  # 去重時間窗口（小時）
MAX_NEWS_AGE_DAYS = 30  # 最大新聞保留天數
MAX_NEWS_PER_PAGE = 50  # 2026-12-02：每頁最多列最新的 50 則（新增搜尋來源後，通用大類頁會變很長）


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

NEWS_STRINGS = {
    "en": {
        "parent": "Health News",
        "title_news": "{name} News",
        "back": "← Back to News Overview",
        "q": "What news is there about {name}?",
        "sum_drug": "<strong>{name}</strong> currently has <strong>{n} news articles</strong>, with {m} predicted indications.",
        "take_drug": "This page combines the AI-predicted indications for {name} with the latest health news. Indications highlighted in orange have recent news coverage.",
        "drug_info": "Drug Information",
        "orig_ind": "Original indication",
        "ev_level": "Evidence level",
        "pred_ind_h": "Predicted indications ({m})",
        "full_report": "View full drug report →",
        "rel_news_h": "Related News ({n})",
        "unknown_date": "Unknown date",
        "source": "Source",
        "no_news": "*No related news yet. When news mentions this drug, it will be collected and shown here automatically.*",
        "disc_label": "Disclaimer",
        "disc_body": "The news on this page is collected automatically and is for research reference only; it does not constitute medical advice.",
        "desc_drug": "Health news related to {name}. Original indication: {ind}. {m} predicted indications.",
        "sum_ind": "<strong>{title}</strong> currently has <strong>{n} news articles</strong> and {m} related drugs.",
        "take_ind": "This page brings together the latest health news about “{kw}” and lists the drugs in the {proj} database whose predicted indications include this disease.",
        "rel_drugs": "Related drug reports",
        "rel_drugs_p": "The predicted indications of the following drugs may be related to this disease:",
        "desc_ind": "Health news about {title}. {n} articles, {m} related drugs.",
        # 2026-12-02：預測與原適應症分開列，每則新聞標出對應依據（news_links.py）
        "pred_drugs": "Drugs with a related predicted indication",
        "pred_drugs_p": "The AI-predicted indications of the following drugs include this disease. Predictions have not been clinically validated:",
        "orig_drugs": "Drugs whose approved use mentions this disease",
        "orig_drugs_p": "The approved-use text of the following drugs mentions this disease. This is an existing use, not a prediction:",
        "basis_h": "Link",
        "basis_pred": "predicted indication “{ind}” ({lvl})",
        "basis_orig": "original (approved) indication",
        "basis_drug": "the news mentions this drug",
    },
    "zh": {
        "parent": "健康新聞",
        "title_news": "{name} 相關新聞",
        "back": "← 返回新聞總覽",
        "q": "{name} 有什麼相關新聞？",
        "sum_drug": "<strong>{name}</strong> 目前有 <strong>{n} 則</strong>相關新聞報導，預測適應症 {m} 個。",
        "take_drug": "本頁整合 {name} 的 AI 預測適應症與最新健康新聞，橘色標示的適應症表示近期有相關新聞報導。",
        "drug_info": "藥物資訊",
        "orig_ind": "原適應症",
        "ev_level": "證據等級",
        "pred_ind_h": "預測適應症（{m} 個）",
        "full_report": "查看完整藥物報告 →",
        "rel_news_h": "相關新聞（{n} 則）",
        "unknown_date": "未知日期",
        "source": "來源",
        "no_news": "*目前沒有相關新聞報導。當有新聞提到此藥物時，系統會自動收集並顯示在這裡。*",
        "disc_label": "免責聲明",
        "disc_body": "本頁新聞由系統自動收集，僅供研究參考，不構成醫療建議。",
        "desc_drug": "{name} 的相關健康新聞報導。原適應症：{ind}。預測適應症 {m} 個。",
        "sum_ind": "<strong>{title}</strong> 目前有 <strong>{n} 則</strong>相關新聞報導，{m} 個相關藥物。",
        "take_ind": "本頁整合「{kw}」相關的最新健康新聞，並分開列出 {proj} 資料庫中預測適應症包含此疾病、以及原適應症提及此疾病的藥物。",
        "rel_drugs": "相關藥物報告",
        "rel_drugs_p": "以下藥物的預測適應症可能與此疾病相關：",
        "desc_ind": "{title} 的相關健康新聞報導。{n} 則新聞、{m} 個相關藥物。",
        "pred_drugs": "預測適應症與此疾病相關的藥物",
        "pred_drugs_p": "以下藥物的 AI 預測適應症包含此疾病；預測尚未經臨床驗證：",
        "orig_drugs": "原適應症提及此疾病的藥物",
        "orig_drugs_p": "以下藥物的原適應症文字提到此疾病；這是已有的用途，不是預測：",
        "basis_h": "對應",
        "basis_pred": "預測適應症「{ind}」（{lvl}）",
        "basis_orig": "原適應症",
        "basis_drug": "新聞提到本藥",
    },
    "es": {
        "parent": "Noticias de salud",
        "title_news": "Noticias sobre {name}",
        "back": "← Volver al resumen de noticias",
        "q": "¿Qué noticias hay sobre {name}?",
        "sum_drug": "<strong>{name}</strong> tiene actualmente <strong>{n} noticias</strong> y {m} indicaciones predichas.",
        "take_drug": "Esta página combina las indicaciones predichas por IA para {name} con las últimas noticias de salud. Las indicaciones resaltadas en naranja cuentan con cobertura informativa reciente.",
        "drug_info": "Información del medicamento",
        "orig_ind": "Indicación original",
        "ev_level": "Nivel de evidencia",
        "pred_ind_h": "Indicaciones predichas ({m})",
        "full_report": "Ver el informe completo del medicamento →",
        "rel_news_h": "Noticias relacionadas ({n})",
        "unknown_date": "Fecha desconocida",
        "source": "Fuente",
        "no_news": "*Todavía no hay noticias relacionadas. Cuando alguna noticia mencione este medicamento, se recopilará y se mostrará aquí automáticamente.*",
        "disc_label": "Descargo de responsabilidad",
        "disc_body": "Las noticias de esta página se recopilan automáticamente y son solo de referencia para investigación; no constituyen asesoramiento médico.",
        "desc_drug": "Noticias de salud relacionadas con {name}. Indicación original: {ind}. {m} indicaciones predichas.",
        "sum_ind": "<strong>{title}</strong> tiene actualmente <strong>{n} noticias</strong> y {m} medicamentos relacionados.",
        "take_ind": "Esta página reúne las últimas noticias de salud sobre «{kw}» y enumera por separado los medicamentos de la base de datos {proj} cuyas indicaciones predichas incluyen esta enfermedad y aquellos cuya indicación original la menciona.",
        "pred_drugs": "Medicamentos con una indicación predicha relacionada",
        "pred_drugs_p": "Las indicaciones predichas por IA de los siguientes medicamentos incluyen esta enfermedad. Las predicciones no han sido validadas clínicamente:",
        "orig_drugs": "Medicamentos cuya indicación original menciona esta enfermedad",
        "orig_drugs_p": "El texto de la indicación original de los siguientes medicamentos menciona esta enfermedad. Es un uso existente, no una predicción:",
        "basis_h": "Relación",
        "basis_pred": "indicación predicha «{ind}» ({lvl})",
        "basis_orig": "indicación original",
        "basis_drug": "la noticia menciona este medicamento",
        "rel_drugs": "Informes de medicamentos relacionados",
        "rel_drugs_p": "Las indicaciones predichas de los siguientes medicamentos pueden estar relacionadas con esta enfermedad:",
        "desc_ind": "Noticias de salud sobre {title}. {n} noticias, {m} medicamentos relacionados.",
    },
    "pt": {
        "parent": "Notícias de Saúde",
        "title_news": "Notícias sobre {name}",
        "back": "← Voltar à visão geral das notícias",
        "q": "Que notícias há sobre {name}?",
        "sum_drug": "<strong>{name}</strong> tem atualmente <strong>{n} notícias</strong> e {m} indicações previstas.",
        "take_drug": "Esta página combina as indicações previstas por IA para {name} com as notícias de saúde mais recentes. As indicações destacadas em laranja têm cobertura noticiosa recente.",
        "drug_info": "Informações do medicamento",
        "orig_ind": "Indicação original",
        "ev_level": "Nível de evidência",
        "pred_ind_h": "Indicações previstas ({m})",
        "full_report": "Ver o relatório completo do medicamento →",
        "rel_news_h": "Notícias relacionadas ({n})",
        "unknown_date": "Data desconhecida",
        "source": "Fonte",
        "no_news": "*Ainda não há notícias relacionadas. Quando uma notícia mencionar este medicamento, ela será recolhida e exibida aqui automaticamente.*",
        "disc_label": "Aviso de isenção de responsabilidade",
        "disc_body": "As notícias desta página são recolhidas automaticamente e servem apenas como referência para investigação; não constituem aconselhamento médico.",
        "desc_drug": "Notícias de saúde relacionadas com {name}. Indicação original: {ind}. {m} indicações previstas.",
        "sum_ind": "<strong>{title}</strong> tem atualmente <strong>{n} notícias</strong> e {m} medicamentos relacionados.",
        "take_ind": "Esta página reúne as notícias de saúde mais recentes sobre «{kw}» e lista separadamente os medicamentos da base de dados {proj} cujas indicações previstas incluem esta doença e aqueles cuja indicação original a menciona.",
        "pred_drugs": "Medicamentos com uma indicação prevista relacionada",
        "pred_drugs_p": "As indicações previstas por IA dos seguintes medicamentos incluem esta doença. As previsões não foram validadas clinicamente:",
        "orig_drugs": "Medicamentos cuja indicação original menciona esta doença",
        "orig_drugs_p": "O texto da indicação original dos seguintes medicamentos menciona esta doença. É um uso existente, não uma previsão:",
        "basis_h": "Relação",
        "basis_pred": "indicação prevista «{ind}» ({lvl})",
        "basis_orig": "indicação original",
        "basis_drug": "a notícia menciona este medicamento",
        "rel_drugs": "Relatórios de medicamentos relacionados",
        "rel_drugs_p": "As indicações previstas dos seguintes medicamentos podem estar relacionadas com esta doença:",
        "desc_ind": "Notícias de saúde sobre {title}. {n} notícias, {m} medicamentos relacionados.",
    },
    "de": {
        "parent": "Gesundheitsnachrichten",
        "title_news": "Nachrichten zu {name}",
        "back": "← Zurück zur Nachrichtenübersicht",
        "q": "Welche Nachrichten gibt es zu {name}?",
        "sum_drug": "<strong>{name}</strong> hat derzeit <strong>{n} Nachrichtenbeiträge</strong> und {m} vorhergesagte Indikationen.",
        "take_drug": "Diese Seite verbindet die KI-vorhergesagten Indikationen für {name} mit den neuesten Gesundheitsnachrichten. Orange hervorgehobene Indikationen wurden kürzlich in den Nachrichten erwähnt.",
        "drug_info": "Arzneimittelinformationen",
        "orig_ind": "Ursprüngliche Indikation",
        "ev_level": "Evidenzniveau",
        "pred_ind_h": "Vorhergesagte Indikationen ({m})",
        "full_report": "Vollständigen Arzneimittelbericht ansehen →",
        "rel_news_h": "Verwandte Nachrichten ({n})",
        "unknown_date": "Unbekanntes Datum",
        "source": "Quelle",
        "no_news": "*Derzeit liegen keine verwandten Nachrichten vor. Sobald eine Meldung dieses Arzneimittel erwähnt, wird sie automatisch erfasst und hier angezeigt.*",
        "disc_label": "Haftungsausschluss",
        "disc_body": "Die Nachrichten auf dieser Seite werden automatisch gesammelt und dienen ausschließlich als Forschungsreferenz; sie stellen keine medizinische Beratung dar.",
        "desc_drug": "Gesundheitsnachrichten zu {name}. Ursprüngliche Indikation: {ind}. {m} vorhergesagte Indikationen.",
        "sum_ind": "<strong>{title}</strong> hat derzeit <strong>{n} Nachrichtenbeiträge</strong> und {m} verwandte Arzneimittel.",
        "take_ind": "Diese Seite bündelt die neuesten Gesundheitsnachrichten zu „{kw}“ und listet getrennt die Arzneimittel aus der {proj}-Datenbank auf, deren vorhergesagte Indikationen diese Krankheit umfassen, und jene, deren ursprüngliche Indikation sie nennt.",
        "pred_drugs": "Arzneimittel mit einer passenden vorhergesagten Indikation",
        "pred_drugs_p": "Die KI-vorhergesagten Indikationen der folgenden Arzneimittel umfassen diese Krankheit. Die Vorhersagen sind klinisch nicht validiert:",
        "orig_drugs": "Arzneimittel, deren ursprüngliche Indikation diese Krankheit nennt",
        "orig_drugs_p": "Der Text der ursprünglichen Indikation der folgenden Arzneimittel nennt diese Krankheit. Das ist eine bestehende Anwendung, keine Vorhersage:",
        "basis_h": "Bezug",
        "basis_pred": "vorhergesagte Indikation „{ind}“ ({lvl})",
        "basis_orig": "ursprüngliche Indikation",
        "basis_drug": "die Meldung nennt dieses Arzneimittel",
        "rel_drugs": "Verwandte Arzneimittelberichte",
        "rel_drugs_p": "Die vorhergesagten Indikationen der folgenden Arzneimittel könnten mit dieser Krankheit zusammenhängen:",
        "desc_ind": "Gesundheitsnachrichten zu {title}. {n} Beiträge, {m} verwandte Arzneimittel.",
    },
    "da": {
        "parent": "Sundhedsnyheder",
        "title_news": "Nyheder om {name}",
        "back": "← Tilbage til nyhedsoversigten",
        "q": "Hvilke nyheder er der om {name}?",
        "sum_drug": "<strong>{name}</strong> har i øjeblikket <strong>{n} nyhedsartikler</strong> og {m} forudsagte indikationer.",
        "take_drug": "Denne side kombinerer de AI-forudsagte indikationer for {name} med de seneste sundhedsnyheder. Indikationer markeret med orange har været omtalt i nyhederne for nylig.",
        "drug_info": "Lægemiddeloplysninger",
        "orig_ind": "Oprindelig indikation",
        "ev_level": "Evidensniveau",
        "pred_ind_h": "Forudsagte indikationer ({m})",
        "full_report": "Se den fulde lægemiddelrapport →",
        "rel_news_h": "Relaterede nyheder ({n})",
        "unknown_date": "Ukendt dato",
        "source": "Kilde",
        "no_news": "*Der er endnu ingen relaterede nyheder. Når en nyhed nævner dette lægemiddel, bliver den automatisk indsamlet og vist her.*",
        "disc_label": "Ansvarsfraskrivelse",
        "disc_body": "Nyhederne på denne side indsamles automatisk og er kun til forskningsbrug; de udgør ikke medicinsk rådgivning.",
        "desc_drug": "Sundhedsnyheder om {name}. Oprindelig indikation: {ind}. {m} forudsagte indikationer.",
        "sum_ind": "<strong>{title}</strong> har i øjeblikket <strong>{n} nyhedsartikler</strong> og {m} relaterede lægemidler.",
        "take_ind": "Denne side samler de seneste sundhedsnyheder om “{kw}” og viser særskilt de lægemidler i {proj}-databasen, hvis forudsagte indikationer omfatter denne sygdom, og dem, hvis oprindelige indikation nævner den.",
        "pred_drugs": "Lægemidler med en relateret forudsagt indikation",
        "pred_drugs_p": "De AI-forudsagte indikationer for følgende lægemidler omfatter denne sygdom. Forudsigelserne er ikke klinisk valideret:",
        "orig_drugs": "Lægemidler, hvis oprindelige indikation nævner denne sygdom",
        "orig_drugs_p": "Teksten for den oprindelige indikation for følgende lægemidler nævner denne sygdom. Det er en eksisterende anvendelse, ikke en forudsigelse:",
        "basis_h": "Sammenhæng",
        "basis_pred": "forudsagt indikation “{ind}” ({lvl})",
        "basis_orig": "oprindelig indikation",
        "basis_drug": "nyheden nævner dette lægemiddel",
        "rel_drugs": "Relaterede lægemiddelrapporter",
        "rel_drugs_p": "De forudsagte indikationer for følgende lægemidler kan være relateret til denne sygdom:",
        "desc_ind": "Sundhedsnyheder om {title}. {n} artikler, {m} relaterede lægemidler.",
    },
    "fi": {
        "parent": "Terveysuutiset",
        "title_news": "{name} – uutiset",
        "back": "← Takaisin uutiskatsaukseen",
        "q": "Mitä uutisia lääkkeestä {name} on?",
        "sum_drug": "Lääkkeestä <strong>{name}</strong> on tällä hetkellä <strong>{n} uutista</strong> ja {m} ennustettua käyttöaihetta.",
        "take_drug": "Tämä sivu yhdistää lääkkeen {name} tekoälyn ennustamat käyttöaiheet tuoreimpiin terveysuutisiin. Oranssilla korostetuista käyttöaiheista on hiljattain uutisoitu.",
        "drug_info": "Lääketiedot",
        "orig_ind": "Alkuperäinen käyttöaihe",
        "ev_level": "Näytön taso",
        "pred_ind_h": "Ennustetut käyttöaiheet ({m})",
        "full_report": "Katso koko lääkeraportti →",
        "rel_news_h": "Aiheeseen liittyvät uutiset ({n})",
        "unknown_date": "Tuntematon päivämäärä",
        "source": "Lähde",
        "no_news": "*Aiheeseen liittyviä uutisia ei vielä ole. Kun uutisessa mainitaan tämä lääke, se kerätään ja näytetään tässä automaattisesti.*",
        "disc_label": "Vastuuvapauslauseke",
        "disc_body": "Tämän sivun uutiset kerätään automaattisesti ja ne on tarkoitettu vain tutkimuskäyttöön; ne eivät ole lääketieteellistä neuvontaa.",
        "desc_drug": "Lääkkeeseen {name} liittyvät terveysuutiset. Alkuperäinen käyttöaihe: {ind}. {m} ennustettua käyttöaihetta.",
        "sum_ind": "Aiheesta <strong>{title}</strong> on tällä hetkellä <strong>{n} uutista</strong> ja {m} siihen liittyvää lääkettä.",
        "take_ind": "Tämä sivu kokoaa tuoreimmat terveysuutiset aiheesta ”{kw}” ja listaa erikseen {proj}-tietokannan lääkkeet, joiden ennustettuihin käyttöaiheisiin tämä sairaus kuuluu, sekä lääkkeet, joiden alkuperäinen käyttöaihe mainitsee sen.",
        "pred_drugs": "Lääkkeet, joilla on aiheeseen liittyvä ennustettu käyttöaihe",
        "pred_drugs_p": "Seuraavien lääkkeiden tekoälyn ennustamiin käyttöaiheisiin kuuluu tämä sairaus. Ennusteita ei ole validoitu kliinisesti:",
        "orig_drugs": "Lääkkeet, joiden alkuperäinen käyttöaihe mainitsee tämän sairauden",
        "orig_drugs_p": "Seuraavien lääkkeiden alkuperäisen käyttöaiheen teksti mainitsee tämän sairauden. Kyse on olemassa olevasta käytöstä, ei ennusteesta:",
        "basis_h": "Yhteys",
        "basis_pred": "ennustettu käyttöaihe ”{ind}” ({lvl})",
        "basis_orig": "alkuperäinen käyttöaihe",
        "basis_drug": "uutinen mainitsee tämän lääkkeen",
        "rel_drugs": "Aiheeseen liittyvät lääkeraportit",
        "rel_drugs_p": "Seuraavien lääkkeiden ennustetut käyttöaiheet voivat liittyä tähän sairauteen:",
        "desc_ind": "Terveysuutiset aiheesta {title}. {n} uutista, {m} liittyvää lääkettä.",
    },
    "fr": {
        "parent": "Actualités santé",
        "title_news": "Actualités sur {name}",
        "back": "← Retour à l’aperçu des actualités",
        "q": "Quelles actualités concernent {name} ?",
        "sum_drug": "<strong>{name}</strong> compte actuellement <strong>{n} articles d’actualité</strong> et {m} indications prédites.",
        "take_drug": "Cette page associe les indications prédites par l’IA pour {name} aux dernières actualités santé. Les indications surlignées en orange ont fait l’objet d’une couverture médiatique récente.",
        "drug_info": "Informations sur le médicament",
        "orig_ind": "Indication initiale",
        "ev_level": "Niveau de preuve",
        "pred_ind_h": "Indications prédites ({m})",
        "full_report": "Voir le rapport complet du médicament →",
        "rel_news_h": "Actualités associées ({n})",
        "unknown_date": "Date inconnue",
        "source": "Source",
        "no_news": "*Aucune actualité associée pour le moment. Dès qu’un article mentionnera ce médicament, il sera collecté et affiché ici automatiquement.*",
        "disc_label": "Avertissement",
        "disc_body": "Les actualités de cette page sont collectées automatiquement et servent uniquement de référence pour la recherche ; elles ne constituent pas un avis médical.",
        "desc_drug": "Actualités santé concernant {name}. Indication initiale : {ind}. {m} indications prédites.",
        "sum_ind": "<strong>{title}</strong> compte actuellement <strong>{n} articles d’actualité</strong> et {m} médicaments associés.",
        "take_ind": "Cette page rassemble les dernières actualités santé sur «&nbsp;{kw}&nbsp;» et répertorie séparément les médicaments de la base {proj} dont les indications prédites incluent cette maladie et ceux dont l'indication d'origine la mentionne.",
        "pred_drugs": "Médicaments ayant une indication prédite liée",
        "pred_drugs_p": "Les indications prédites par l'IA des médicaments suivants incluent cette maladie. Les prédictions n'ont pas été validées cliniquement :",
        "orig_drugs": "Médicaments dont l'indication d'origine mentionne cette maladie",
        "orig_drugs_p": "Le texte de l'indication d'origine des médicaments suivants mentionne cette maladie. Il s'agit d'un usage existant, pas d'une prédiction :",
        "basis_h": "Lien",
        "basis_pred": "indication prédite «&nbsp;{ind}&nbsp;» ({lvl})",
        "basis_orig": "indication d'origine",
        "basis_drug": "l'article mentionne ce médicament",
        "rel_drugs": "Rapports de médicaments associés",
        "rel_drugs_p": "Les indications prédites des médicaments suivants pourraient être liées à cette maladie :",
        "desc_ind": "Actualités santé sur {title}. {n} articles, {m} médicaments associés.",
    },
    "it": {
        "parent": "Notizie sulla salute",
        "title_news": "Notizie su {name}",
        "back": "← Torna alla panoramica delle notizie",
        "q": "Quali notizie riguardano {name}?",
        "sum_drug": "<strong>{name}</strong> conta attualmente <strong>{n} notizie</strong> e {m} indicazioni previste.",
        "take_drug": "Questa pagina combina le indicazioni previste dall’IA per {name} con le ultime notizie sulla salute. Le indicazioni evidenziate in arancione sono state oggetto di notizie recenti.",
        "drug_info": "Informazioni sul farmaco",
        "orig_ind": "Indicazione originale",
        "ev_level": "Livello di evidenza",
        "pred_ind_h": "Indicazioni previste ({m})",
        "full_report": "Vedi il rapporto completo sul farmaco →",
        "rel_news_h": "Notizie correlate ({n})",
        "unknown_date": "Data sconosciuta",
        "source": "Fonte",
        "no_news": "*Al momento non ci sono notizie correlate. Quando una notizia menzionerà questo farmaco, verrà raccolta e mostrata qui automaticamente.*",
        "disc_label": "Avvertenza",
        "disc_body": "Le notizie di questa pagina sono raccolte automaticamente e hanno solo valore di riferimento per la ricerca; non costituiscono un parere medico.",
        "desc_drug": "Notizie sulla salute relative a {name}. Indicazione originale: {ind}. {m} indicazioni previste.",
        "sum_ind": "<strong>{title}</strong> conta attualmente <strong>{n} notizie</strong> e {m} farmaci correlati.",
        "take_ind": "Questa pagina raccoglie le ultime notizie sulla salute riguardanti «{kw}» ed elenca separatamente i farmaci della banca dati {proj} le cui indicazioni previste includono questa malattia e quelli la cui indicazione originale la menziona.",
        "pred_drugs": "Farmaci con un'indicazione prevista correlata",
        "pred_drugs_p": "Le indicazioni previste dall'IA dei seguenti farmaci includono questa malattia. Le previsioni non sono state validate clinicamente:",
        "orig_drugs": "Farmaci la cui indicazione originale menziona questa malattia",
        "orig_drugs_p": "Il testo dell'indicazione originale dei seguenti farmaci menziona questa malattia. Si tratta di un uso esistente, non di una previsione:",
        "basis_h": "Collegamento",
        "basis_pred": "indicazione prevista «{ind}» ({lvl})",
        "basis_orig": "indicazione originale",
        "basis_drug": "la notizia menziona questo farmaco",
        "rel_drugs": "Rapporti sui farmaci correlati",
        "rel_drugs_p": "Le indicazioni previste dei seguenti farmaci potrebbero essere correlate a questa malattia:",
        "desc_ind": "Notizie sulla salute su {title}. {n} notizie, {m} farmaci correlati.",
    },
    "ja": {
        "parent": "健康ニュース",
        "title_news": "{name} 関連ニュース",
        "back": "← ニュース一覧に戻る",
        "q": "{name} に関するニュースは？",
        "sum_drug": "<strong>{name}</strong> には現在 <strong>{n} 件</strong>の関連ニュースがあり、予測適応症は {m} 件です。",
        "take_drug": "このページは {name} のAI予測適応症と最新の健康ニュースをまとめたものです。オレンジ色で示された適応症は、最近ニュースで取り上げられたことを示します。",
        "drug_info": "医薬品情報",
        "orig_ind": "既存適応症",
        "ev_level": "エビデンスレベル",
        "pred_ind_h": "予測適応症（{m} 件）",
        "full_report": "医薬品レポート全文を見る →",
        "rel_news_h": "関連ニュース（{n} 件）",
        "unknown_date": "日付不明",
        "source": "出典",
        "no_news": "*現在、関連ニュースはありません。この医薬品に言及するニュースが出ると、自動的に収集されここに表示されます。*",
        "disc_label": "免責事項",
        "disc_body": "本ページのニュースはシステムが自動収集したものであり、研究上の参考情報にすぎず、医療アドバイスを構成するものではありません。",
        "desc_drug": "{name} に関する健康ニュース。既存適応症：{ind}。予測適応症 {m} 件。",
        "sum_ind": "<strong>{title}</strong> には現在 <strong>{n} 件</strong>の関連ニュースと {m} 件の関連医薬品があります。",
        "take_ind": "このページは「{kw}」に関する最新の健康ニュースをまとめ、{proj} データベースで予測適応症にこの疾患を含む医薬品と、既存の適応症にこの疾患が記載されている医薬品を分けて表示します。",
        "pred_drugs": "予測適応症がこの疾患に関連する医薬品",
        "pred_drugs_p": "以下の医薬品の AI 予測適応症にこの疾患が含まれます。予測は臨床的に検証されていません：",
        "orig_drugs": "既存の適応症にこの疾患が記載されている医薬品",
        "orig_drugs_p": "以下の医薬品の既存の適応症の記載にこの疾患が含まれます。これは既存の用途で、予測ではありません：",
        "basis_h": "対応",
        "basis_pred": "予測適応症「{ind}」（{lvl}）",
        "basis_orig": "既存の適応症",
        "basis_drug": "ニュースが本剤に言及",
        "rel_drugs": "関連医薬品レポート",
        "rel_drugs_p": "以下の医薬品の予測適応症は、この疾患と関連している可能性があります：",
        "desc_ind": "{title} に関する健康ニュース。ニュース {n} 件、関連医薬品 {m} 件。",
    },
    "ko": {
        "parent": "건강 뉴스",
        "title_news": "{name} 관련 뉴스",
        "back": "← 뉴스 전체 보기로 돌아가기",
        "q": "{name} 관련 뉴스는 무엇인가요?",
        "sum_drug": "<strong>{name}</strong> 관련 뉴스는 현재 <strong>{n}건</strong>이며, 예측 적응증은 {m}개입니다.",
        "take_drug": "이 페이지는 {name}의 AI 예측 적응증과 최신 건강 뉴스를 함께 보여줍니다. 주황색으로 표시된 적응증은 최근 뉴스에 보도된 것입니다.",
        "drug_info": "의약품 정보",
        "orig_ind": "기존 적응증",
        "ev_level": "근거 수준",
        "pred_ind_h": "예측 적응증 ({m}개)",
        "full_report": "전체 의약품 보고서 보기 →",
        "rel_news_h": "관련 뉴스 ({n}건)",
        "unknown_date": "날짜 미상",
        "source": "출처",
        "no_news": "*현재 관련 뉴스가 없습니다. 이 의약품을 언급한 뉴스가 나오면 자동으로 수집되어 여기에 표시됩니다.*",
        "disc_label": "면책 조항",
        "disc_body": "이 페이지의 뉴스는 시스템이 자동으로 수집한 것으로 연구 참고용일 뿐이며 의학적 조언을 구성하지 않습니다.",
        "desc_drug": "{name} 관련 건강 뉴스. 기존 적응증: {ind}. 예측 적응증 {m}개.",
        "sum_ind": "<strong>{title}</strong> 관련 뉴스는 현재 <strong>{n}건</strong>이며, 관련 의약품은 {m}개입니다.",
        "take_ind": "이 페이지는 ‘{kw}’ 관련 최신 건강 뉴스를 모으고, {proj} 데이터베이스에서 예측 적응증에 이 질환이 포함된 의약품과 기존 적응증에 이 질환이 언급된 의약품을 나누어 보여줍니다.",
        "pred_drugs": "예측 적응증이 이 질환과 관련된 의약품",
        "pred_drugs_p": "다음 의약품의 AI 예측 적응증에 이 질환이 포함됩니다. 예측은 임상적으로 검증되지 않았습니다:",
        "orig_drugs": "기존 적응증에 이 질환이 언급된 의약품",
        "orig_drugs_p": "다음 의약품의 기존 적응증 문구에 이 질환이 언급됩니다. 이는 기존 용도이며 예측이 아닙니다:",
        "basis_h": "연결 근거",
        "basis_pred": "예측 적응증 ‘{ind}’ ({lvl})",
        "basis_orig": "기존 적응증",
        "basis_drug": "뉴스가 이 약을 언급",
        "rel_drugs": "관련 의약품 보고서",
        "rel_drugs_p": "다음 의약품의 예측 적응증이 이 질환과 관련 있을 수 있습니다:",
        "desc_ind": "{title} 관련 건강 뉴스. 뉴스 {n}건, 관련 의약품 {m}개.",
    },
    "ms": {
        "parent": "Berita Kesihatan",
        "title_news": "Berita berkaitan {name}",
        "back": "← Kembali ke ringkasan berita",
        "q": "Apakah berita berkaitan {name}?",
        "sum_drug": "<strong>{name}</strong> kini mempunyai <strong>{n} berita</strong> dan {m} indikasi diramal.",
        "take_drug": "Halaman ini menggabungkan indikasi ramalan AI bagi {name} dengan berita kesihatan terkini. Indikasi yang ditandakan oren mempunyai liputan berita terbaharu.",
        "drug_info": "Maklumat ubat",
        "orig_ind": "Indikasi asal",
        "ev_level": "Tahap bukti",
        "pred_ind_h": "Indikasi diramal ({m})",
        "full_report": "Lihat laporan penuh ubat →",
        "rel_news_h": "Berita berkaitan ({n})",
        "unknown_date": "Tarikh tidak diketahui",
        "source": "Sumber",
        "no_news": "*Tiada berita berkaitan buat masa ini. Apabila ada berita menyebut ubat ini, ia akan dikumpulkan dan dipaparkan di sini secara automatik.*",
        "disc_label": "Penafian",
        "disc_body": "Berita di halaman ini dikumpulkan secara automatik dan hanya sebagai rujukan penyelidikan; ia bukan nasihat perubatan.",
        "desc_drug": "Berita kesihatan berkaitan {name}. Indikasi asal: {ind}. {m} indikasi diramal.",
        "sum_ind": "<strong>{title}</strong> kini mempunyai <strong>{n} berita</strong> dan {m} ubat berkaitan.",
        "take_ind": "Halaman ini menghimpunkan berita kesihatan terkini tentang “{kw}” dan menyenaraikan secara berasingan ubat dalam pangkalan data {proj} yang indikasi ramalannya merangkumi penyakit ini serta ubat yang indikasi asalnya menyebut penyakit ini.",
        "pred_drugs": "Ubat dengan indikasi ramalan yang berkaitan",
        "pred_drugs_p": "Indikasi ramalan AI bagi ubat berikut merangkumi penyakit ini. Ramalan belum disahkan secara klinikal:",
        "orig_drugs": "Ubat yang indikasi asalnya menyebut penyakit ini",
        "orig_drugs_p": "Teks indikasi asal bagi ubat berikut menyebut penyakit ini. Ini ialah kegunaan sedia ada, bukan ramalan:",
        "basis_h": "Kaitan",
        "basis_pred": "indikasi ramalan “{ind}” ({lvl})",
        "basis_orig": "indikasi asal",
        "basis_drug": "berita menyebut ubat ini",
        "rel_drugs": "Laporan ubat berkaitan",
        "rel_drugs_p": "Indikasi ramalan bagi ubat berikut mungkin berkaitan dengan penyakit ini:",
        "desc_ind": "Berita kesihatan tentang {title}. {n} berita, {m} ubat berkaitan.",
    },
    "nl": {
        "parent": "Gezondheidsnieuws",
        "title_news": "Nieuws over {name}",
        "back": "← Terug naar nieuwsoverzicht",
        "q": "Welk nieuws is er over {name}?",
        "sum_drug": "<strong>{name}</strong> heeft momenteel <strong>{n} nieuwsberichten</strong> en {m} voorspelde indicaties.",
        "take_drug": "Deze pagina combineert de door AI voorspelde indicaties voor {name} met het laatste gezondheidsnieuws. Oranje gemarkeerde indicaties zijn recent in het nieuws geweest.",
        "drug_info": "Geneesmiddelinformatie",
        "orig_ind": "Oorspronkelijke indicatie",
        "ev_level": "Bewijsniveau",
        "pred_ind_h": "Voorspelde indicaties ({m})",
        "full_report": "Bekijk het volledige geneesmiddelrapport →",
        "rel_news_h": "Gerelateerd nieuws ({n})",
        "unknown_date": "Onbekende datum",
        "source": "Bron",
        "no_news": "*Er is nog geen gerelateerd nieuws. Zodra een bericht dit geneesmiddel noemt, wordt het automatisch verzameld en hier getoond.*",
        "disc_label": "Disclaimer",
        "disc_body": "Het nieuws op deze pagina wordt automatisch verzameld en dient uitsluitend als onderzoeksreferentie; het vormt geen medisch advies.",
        "desc_drug": "Gezondheidsnieuws over {name}. Oorspronkelijke indicatie: {ind}. {m} voorspelde indicaties.",
        "sum_ind": "<strong>{title}</strong> heeft momenteel <strong>{n} nieuwsberichten</strong> en {m} gerelateerde geneesmiddelen.",
        "take_ind": "Deze pagina bundelt het laatste gezondheidsnieuws over “{kw}” en toont afzonderlijk de geneesmiddelen in de {proj}-database waarvan de voorspelde indicaties deze ziekte omvatten en die waarvan de oorspronkelijke indicatie haar noemt.",
        "pred_drugs": "Geneesmiddelen met een gerelateerde voorspelde indicatie",
        "pred_drugs_p": "De door AI voorspelde indicaties van de volgende geneesmiddelen omvatten deze ziekte. De voorspellingen zijn niet klinisch gevalideerd:",
        "orig_drugs": "Geneesmiddelen waarvan de oorspronkelijke indicatie deze ziekte noemt",
        "orig_drugs_p": "De tekst van de oorspronkelijke indicatie van de volgende geneesmiddelen noemt deze ziekte. Dit is een bestaand gebruik, geen voorspelling:",
        "basis_h": "Verband",
        "basis_pred": "voorspelde indicatie “{ind}” ({lvl})",
        "basis_orig": "oorspronkelijke indicatie",
        "basis_drug": "het nieuws noemt dit geneesmiddel",
        "rel_drugs": "Gerelateerde geneesmiddelrapporten",
        "rel_drugs_p": "De voorspelde indicaties van de volgende geneesmiddelen kunnen met deze ziekte samenhangen:",
        "desc_ind": "Gezondheidsnieuws over {title}. {n} berichten, {m} gerelateerde geneesmiddelen.",
    },
    "no": {
        "parent": "Helsenyheter",
        "title_news": "Nyheter om {name}",
        "back": "← Tilbake til nyhetsoversikten",
        "q": "Hvilke nyheter finnes om {name}?",
        "sum_drug": "<strong>{name}</strong> har for tiden <strong>{n} nyhetssaker</strong> og {m} predikerte indikasjoner.",
        "take_drug": "Denne siden kombinerer de AI-predikerte indikasjonene for {name} med de siste helsenyhetene. Indikasjoner merket med oransje har vært omtalt i nyhetene nylig.",
        "drug_info": "Legemiddelinformasjon",
        "orig_ind": "Opprinnelig indikasjon",
        "ev_level": "Evidensnivå",
        "pred_ind_h": "Predikerte indikasjoner ({m})",
        "full_report": "Se hele legemiddelrapporten →",
        "rel_news_h": "Relaterte nyheter ({n})",
        "unknown_date": "Ukjent dato",
        "source": "Kilde",
        "no_news": "*Det finnes ingen relaterte nyheter ennå. Når en nyhet nevner dette legemidlet, blir den automatisk samlet inn og vist her.*",
        "disc_label": "Ansvarsfraskrivelse",
        "disc_body": "Nyhetene på denne siden samles inn automatisk og er kun ment som forskningsreferanse; de utgjør ikke medisinsk rådgivning.",
        "desc_drug": "Helsenyheter om {name}. Opprinnelig indikasjon: {ind}. {m} predikerte indikasjoner.",
        "sum_ind": "<strong>{title}</strong> har for tiden <strong>{n} nyhetssaker</strong> og {m} relaterte legemidler.",
        "take_ind": "Denne siden samler de siste helsenyhetene om «{kw}» og viser separat legemidlene i {proj}-databasen der de predikerte indikasjonene omfatter denne sykdommen, og dem der den opprinnelige indikasjonen nevner den.",
        "pred_drugs": "Legemidler med en relatert predikert indikasjon",
        "pred_drugs_p": "De AI-predikerte indikasjonene for følgende legemidler omfatter denne sykdommen. Prediksjonene er ikke klinisk validert:",
        "orig_drugs": "Legemidler der den opprinnelige indikasjonen nevner denne sykdommen",
        "orig_drugs_p": "Teksten for den opprinnelige indikasjonen for følgende legemidler nevner denne sykdommen. Dette er en eksisterende bruk, ikke en prediksjon:",
        "basis_h": "Sammenheng",
        "basis_pred": "predikert indikasjon «{ind}» ({lvl})",
        "basis_orig": "opprinnelig indikasjon",
        "basis_drug": "nyheten nevner dette legemidlet",
        "rel_drugs": "Relaterte legemiddelrapporter",
        "rel_drugs_p": "De predikerte indikasjonene for følgende legemidler kan være relatert til denne sykdommen:",
        "desc_ind": "Helsenyheter om {title}. {n} saker, {m} relaterte legemidler.",
    },
    "sv": {
        "parent": "Hälsonyheter",
        "title_news": "Nyheter om {name}",
        "back": "← Tillbaka till nyhetsöversikten",
        "q": "Vilka nyheter finns om {name}?",
        "sum_drug": "<strong>{name}</strong> har för närvarande <strong>{n} nyhetsartiklar</strong> och {m} förutsagda indikationer.",
        "take_drug": "Den här sidan kombinerar de AI-förutsagda indikationerna för {name} med de senaste hälsonyheterna. Indikationer markerade i orange har uppmärksammats i nyheterna nyligen.",
        "drug_info": "Läkemedelsinformation",
        "orig_ind": "Ursprunglig indikation",
        "ev_level": "Evidensnivå",
        "pred_ind_h": "Förutsagda indikationer ({m})",
        "full_report": "Se hela läkemedelsrapporten →",
        "rel_news_h": "Relaterade nyheter ({n})",
        "unknown_date": "Okänt datum",
        "source": "Källa",
        "no_news": "*Det finns inga relaterade nyheter ännu. När en nyhet nämner detta läkemedel samlas den in och visas här automatiskt.*",
        "disc_label": "Ansvarsfriskrivning",
        "disc_body": "Nyheterna på den här sidan samlas in automatiskt och är endast avsedda som forskningsreferens; de utgör inte medicinsk rådgivning.",
        "desc_drug": "Hälsonyheter om {name}. Ursprunglig indikation: {ind}. {m} förutsagda indikationer.",
        "sum_ind": "<strong>{title}</strong> har för närvarande <strong>{n} nyhetsartiklar</strong> och {m} relaterade läkemedel.",
        "take_ind": "Den här sidan samlar de senaste hälsonyheterna om ”{kw}” och listar separat de läkemedel i {proj}-databasen vars förutsagda indikationer omfattar sjukdomen och de vars ursprungliga indikation nämner den.",
        "pred_drugs": "Läkemedel med en relaterad förutsagd indikation",
        "pred_drugs_p": "De AI-förutsagda indikationerna för följande läkemedel omfattar denna sjukdom. Förutsägelserna är inte kliniskt validerade:",
        "orig_drugs": "Läkemedel vars ursprungliga indikation nämner denna sjukdom",
        "orig_drugs_p": "Texten för den ursprungliga indikationen för följande läkemedel nämner denna sjukdom. Det är en befintlig användning, inte en förutsägelse:",
        "basis_h": "Koppling",
        "basis_pred": "förutsagd indikation ”{ind}” ({lvl})",
        "basis_orig": "ursprunglig indikation",
        "basis_drug": "nyheten nämner detta läkemedel",
        "rel_drugs": "Relaterade läkemedelsrapporter",
        "rel_drugs_p": "De förutsagda indikationerna för följande läkemedel kan vara relaterade till denna sjukdom:",
        "desc_ind": "Hälsonyheter om {title}. {n} artiklar, {m} relaterade läkemedel.",
    },
    "ar": {
        "parent": "أخبار صحية",
        "title_news": "أخبار عن {name}",
        "back": "← العودة إلى نظرة عامة على الأخبار",
        "q": "ما الأخبار المتعلقة بـ {name}؟",
        "sum_drug": "يوجد حاليًا <strong>{n} خبرًا</strong> عن <strong>{name}</strong>، مع {m} من دواعي الاستعمال المتوقعة.",
        "take_drug": "تجمع هذه الصفحة بين دواعي الاستعمال التي تنبأ بها الذكاء الاصطناعي لـ {name} وأحدث الأخبار الصحية. الدواعي المميزة باللون البرتقالي وردت في أخبار حديثة.",
        "drug_info": "معلومات الدواء",
        "orig_ind": "دواعي الاستعمال الأصلية",
        "ev_level": "مستوى الأدلة",
        "pred_ind_h": "دواعي الاستعمال المتوقعة ({m})",
        "full_report": "عرض تقرير الدواء الكامل ←",
        "rel_news_h": "أخبار ذات صلة ({n})",
        "unknown_date": "تاريخ غير معروف",
        "source": "المصدر",
        "no_news": "*لا توجد أخبار ذات صلة حتى الآن. عندما يرد ذكر هذا الدواء في الأخبار، سيتم جمعه وعرضه هنا تلقائيًا.*",
        "disc_label": "إخلاء المسؤولية",
        "disc_body": "تُجمع أخبار هذه الصفحة تلقائيًا وهي للاطلاع البحثي فقط ولا تشكل نصيحة طبية.",
        "desc_drug": "أخبار صحية متعلقة بـ {name}. دواعي الاستعمال الأصلية: {ind}. {m} من دواعي الاستعمال المتوقعة.",
        "sum_ind": "يوجد حاليًا <strong>{n} خبرًا</strong> عن <strong>{title}</strong> و{m} من الأدوية ذات الصلة.",
        "take_ind": "تجمع هذه الصفحة أحدث الأخبار الصحية عن «{kw}» وتعرض بشكل منفصل أدوية قاعدة بيانات {proj} التي تشمل دواعي استعمالها المتوقعة هذا المرض، والأدوية التي تذكره دواعي استعمالها الأصلية.",
        "pred_drugs": "أدوية لها داعٍ متوقع ذو صلة",
        "pred_drugs_p": "تشمل دواعي الاستعمال التي تنبأ بها الذكاء الاصطناعي للأدوية التالية هذا المرض. لم يتم التحقق من التنبؤات سريريًا:",
        "orig_drugs": "أدوية تذكر دواعي استعمالها الأصلية هذا المرض",
        "orig_drugs_p": "يذكر نص دواعي الاستعمال الأصلية للأدوية التالية هذا المرض. هذا استعمال قائم وليس تنبؤًا:",
        "basis_h": "الصلة",
        "basis_pred": "داعي الاستعمال المتوقع «{ind}» ({lvl})",
        "basis_orig": "دواعي الاستعمال الأصلية",
        "basis_drug": "الخبر يذكر هذا الدواء",
        "rel_drugs": "تقارير الأدوية ذات الصلة",
        "rel_drugs_p": "قد تكون دواعي الاستعمال المتوقعة للأدوية التالية ذات صلة بهذا المرض:",
        "desc_ind": "أخبار صحية عن {title}. {n} خبرًا، {m} من الأدوية ذات الصلة.",
    },
    "th": {
        "parent": "ข่าวสุขภาพ",
        "title_news": "ข่าวเกี่ยวกับ {name}",
        "back": "← กลับไปที่ภาพรวมข่าว",
        "q": "มีข่าวอะไรเกี่ยวกับ {name} บ้าง",
        "sum_drug": "ขณะนี้ <strong>{name}</strong> มีข่าวที่เกี่ยวข้อง <strong>{n} ข่าว</strong> และข้อบ่งใช้ที่คาดการณ์ {m} รายการ",
        "take_drug": "หน้านี้รวมข้อบ่งใช้ที่คาดการณ์โดย AI ของ {name} เข้ากับข่าวสุขภาพล่าสุด ข้อบ่งใช้ที่เน้นสีส้มคือรายการที่มีข่าวรายงานเมื่อเร็ว ๆ นี้",
        "drug_info": "ข้อมูลยา",
        "orig_ind": "ข้อบ่งใช้เดิม",
        "ev_level": "ระดับหลักฐาน",
        "pred_ind_h": "ข้อบ่งใช้ที่คาดการณ์ ({m} รายการ)",
        "full_report": "ดูรายงานยาฉบับเต็ม →",
        "rel_news_h": "ข่าวที่เกี่ยวข้อง ({n} ข่าว)",
        "unknown_date": "ไม่ทราบวันที่",
        "source": "แหล่งที่มา",
        "no_news": "*ยังไม่มีข่าวที่เกี่ยวข้อง เมื่อมีข่าวกล่าวถึงยานี้ ระบบจะรวบรวมและแสดงที่นี่โดยอัตโนมัติ*",
        "disc_label": "ข้อจำกัดความรับผิดชอบ",
        "disc_body": "ข่าวในหน้านี้รวบรวมโดยระบบอัตโนมัติ ใช้เพื่อการอ้างอิงเชิงวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์",
        "desc_drug": "ข่าวสุขภาพที่เกี่ยวข้องกับ {name} ข้อบ่งใช้เดิม: {ind} ข้อบ่งใช้ที่คาดการณ์ {m} รายการ",
        "sum_ind": "ขณะนี้ <strong>{title}</strong> มีข่าวที่เกี่ยวข้อง <strong>{n} ข่าว</strong> และยาที่เกี่ยวข้อง {m} รายการ",
        "take_ind": "หน้านี้รวบรวมข่าวสุขภาพล่าสุดเกี่ยวกับ “{kw}” และแยกแสดงยาในฐานข้อมูล {proj} ที่มีโรคนี้อยู่ในข้อบ่งใช้ที่คาดการณ์ กับยาที่ข้อบ่งใช้เดิมกล่าวถึงโรคนี้",
        "pred_drugs": "ยาที่มีข้อบ่งใช้ที่คาดการณ์เกี่ยวข้องกับโรคนี้",
        "pred_drugs_p": "ข้อบ่งใช้ที่ AI คาดการณ์ของยาต่อไปนี้รวมโรคนี้ไว้ การคาดการณ์ยังไม่ผ่านการตรวจสอบทางคลินิก:",
        "orig_drugs": "ยาที่ข้อบ่งใช้เดิมกล่าวถึงโรคนี้",
        "orig_drugs_p": "ข้อความข้อบ่งใช้เดิมของยาต่อไปนี้กล่าวถึงโรคนี้ เป็นการใช้ที่มีอยู่แล้ว ไม่ใช่การคาดการณ์:",
        "basis_h": "ความเกี่ยวข้อง",
        "basis_pred": "ข้อบ่งใช้ที่คาดการณ์ “{ind}” ({lvl})",
        "basis_orig": "ข้อบ่งใช้เดิม",
        "basis_drug": "ข่าวกล่าวถึงยานี้",
        "rel_drugs": "รายงานยาที่เกี่ยวข้อง",
        "rel_drugs_p": "ข้อบ่งใช้ที่คาดการณ์ของยาต่อไปนี้อาจเกี่ยวข้องกับโรคนี้:",
        "desc_ind": "ข่าวสุขภาพเกี่ยวกับ {title} ข่าว {n} รายการ ยาที่เกี่ยวข้อง {m} รายการ",
    },
}

PROJECT_NAME = PROJECT_ROOT.name
LANG = LANG_BY_PROJECT.get(PROJECT_NAME, "en")
N = {**NEWS_STRINGS["en"], **NEWS_STRINGS.get(LANG, {})}  # 缺的字串退回英文



# 2026-10-17：藥物連結一律用頁面實際網址（Jekyll :name 會把 _ 轉成 -；明寫 permalink 者照 permalink），
# 舊 ID 轉址頁換成目標頁，noindex 頁與不存在的藥不給連結。
_DRUG_URLS = None


def drug_url(slug):
    global _DRUG_URLS
    if _DRUG_URLS is None:
        _DRUG_URLS = {}
        for f in (Path(__file__).parent.parent / "docs" / "_drugs").glob("*.md"):
            t = f.read_text(encoding="utf-8", errors="replace")
            if 'http-equiv="refresh"' in t:
                m = re.search(r'url=(/drugs/[^"]+/)"', t)
                url = m.group(1) if m else None
            elif re.search(r"^noindex:\s*true", t[:2000], re.M):
                url = None
            else:
                pm = re.search(r"^permalink:\s*(\S+)", t[:2000], re.M)
                url = pm.group(1) if pm else "/drugs/" + re.sub(r"[\W_]+", "-", f.stem).strip("-").lower() + "/"
            _DRUG_URLS[f.stem] = url
            _DRUG_URLS.setdefault(f.stem.lower(), url)
    s = str(slug or "")
    return _DRUG_URLS.get(s) or _DRUG_URLS.get(s.lower())


def drug_url_slug(slug):
    u = drug_url(slug)
    return u.strip("/").split("/")[-1] if u else None


def report_link(slug, label):
    u = drug_url(slug)
    return f"<p><a href=\"{{{{ '{u}' | relative_url }}}}\">{label}</a></p>" if u else ""

def _news_parent() -> str:
    """新聞頁的 Jekyll 母頁標題：以站台自己的 docs/news.md 為準，沒有才用字串表。"""
    nav = DOCS_DIR / "news.md"
    if nav.exists():
        import re as _re
        m = _re.search(r"^title:\s*(.+?)\s*$", nav.read_text(encoding="utf-8"), _re.M)
        if m:
            return m.group(1).strip().strip('"').strip("'")
    return N["parent"]


NEWS_PARENT = _news_parent()


def load_json(path: Path) -> dict | list:
    """載入 JSON 檔案"""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(data: dict | list, path: Path):
    """儲存 JSON 檔案"""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _iso(value, fallback: str) -> str:
    """發布時間轉成有時區的 ISO 8601（RFC 822 也接受）；解析不了用來源檔的 fetched_at。"""
    for v in (value, fallback):
        if not isinstance(v, str) or not v.strip() or v.strip() == "None":
            continue
        try:
            dt = datetime.fromisoformat(v.strip().replace("Z", "+00:00"))
        except ValueError:
            try:
                dt = parsedate_to_datetime(v.strip())
            except (TypeError, ValueError):
                continue
        return (dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)).isoformat()
    return datetime.now(timezone.utc).isoformat()


def source_items(data, source_name: str) -> list[dict]:
    """來源檔的新聞清單轉成統一格式（id、title、published、summary、sources）。
    2026-12-03：以前只讀 "news"，google_rss.json 等存在 "articles"／"items"（Ca／Hk／Sg 是 {"articles": {"all": [...]}}）
    的來源一直沒被讀到；已是統一格式的欄位不動。"""
    if not isinstance(data, dict):
        return []
    raw = data.get("news")
    if not isinstance(raw, list):
        raw = None
        for k in ("articles", "items"):
            v = data.get(k)
            if isinstance(v, dict):
                v = v.get("all")
            if isinstance(v, list):
                raw = v
                break
    fetched = data.get("fetched_at") or ""
    out = []
    for it in raw or []:
        if not isinstance(it, dict):
            continue
        title = str(it.get("title") or "").strip()
        link = it.get("link") or it.get("url") or ""
        sources = it.get("sources")
        if not sources:
            src = it.get("source")
            name = src.get("name") if isinstance(src, dict) else src
            sources = [{"name": str(name or source_name), "link": link}] if link else []
        if not title or not sources:
            continue
        item = dict(it)
        item["title"] = title
        item["sources"] = sources
        item["id"] = str(it.get("id") or it.get("article_id")
                         or hashlib.sha256(f"{title}:{sources[0].get('link', '')}".encode()).hexdigest()[:12])
        item["published"] = _iso(it.get("published") or it.get("published_date") or it.get("pub_date"), fetched)
        summary = it.get("summary") or it.get("description") or ""
        item["summary"] = "" if summary in (None, "None") else str(summary)
        out.append(item)
    return out


def load_all_sources() -> list[dict]:
    """載入所有來源的新聞"""
    all_news = []
    excluded = {"keywords.json", "matched_news.json", "synonyms.json", "synonyms_auto.json"}

    for json_file in DATA_DIR.glob("*.json"):
        if json_file.name in excluded:
            continue

        try:
            data = load_json(json_file)
            source_name = data.get("source", json_file.stem)
            news_items = source_items(data, source_name)
            print(f"  - {json_file.name}: {len(news_items)} 則")

            for item in news_items:
                item["_source_file"] = source_name
                all_news.append(item)

        except Exception as e:
            print(f"  警告: 無法載入 {json_file.name} - {e}")

    return all_news


def filter_old_news(news_items: list[dict]) -> list[dict]:
    """過濾超過 30 天的舊新聞"""
    cutoff = datetime.now(timezone.utc) - timedelta(days=MAX_NEWS_AGE_DAYS)
    filtered = []

    for item in news_items:
        try:
            published = datetime.fromisoformat(item.get("published", ""))
            if published >= cutoff:
                filtered.append(item)
        except (ValueError, TypeError):
            # 無法解析日期，保留
            filtered.append(item)

    removed = len(news_items) - len(filtered)
    if removed > 0:
        print(f"  過濾舊新聞: {removed} 則")

    return filtered


def title_similarity(title1: str, title2: str) -> float:
    """計算兩個標題的相似度"""
    # 移除來源標記（如「- 聯合報」）
    clean1 = re.sub(r"\s*[-–—]\s*[^\s]+$", "", title1).strip()
    clean2 = re.sub(r"\s*[-–—]\s*[^\s]+$", "", title2).strip()

    return SequenceMatcher(None, clean1, clean2).ratio()


def deduplicate_news(news_items: list[dict]) -> list[dict]:
    """跨站去重，合併相似新聞的來源"""
    # 按發布時間排序（最新的在前）
    sorted_news = sorted(
        news_items,
        key=lambda x: x.get("published", ""),
        reverse=True
    )

    merged = []
    used_indices = set()

    for i, item in enumerate(sorted_news):
        if i in used_indices:
            continue

        # 找出相似的新聞
        similar_items = [item]
        item_time = datetime.fromisoformat(
            item.get("published", datetime.now(timezone.utc).isoformat())
        )

        for j, other in enumerate(sorted_news[i + 1:], start=i + 1):
            if j in used_indices:
                continue

            # 檢查時間窗口
            other_time = datetime.fromisoformat(
                other.get("published", datetime.now(timezone.utc).isoformat())
            )
            time_diff = abs((item_time - other_time).total_seconds() / 3600)

            if time_diff > TIME_WINDOW_HOURS:
                continue

            # 檢查標題相似度
            if title_similarity(item["title"], other["title"]) >= SIMILARITY_THRESHOLD:
                similar_items.append(other)
                used_indices.add(j)

        # 合併來源
        all_sources = []
        seen_links = set()
        for sim_item in similar_items:
            for source in sim_item.get("sources", []):
                if source["link"] not in seen_links:
                    seen_links.add(source["link"])
                    all_sources.append(source)

        # 使用最早的發布時間
        earliest_time = min(
            datetime.fromisoformat(s.get("published", datetime.now(timezone.utc).isoformat()))
            for s in similar_items
        )

        merged_item = {
            "id": item["id"],
            "title": re.sub(r"\s*[-–—]\s*[^\s]+$", "", item["title"]).strip(),
            "published": earliest_time.isoformat(),
            "summary": item.get("summary", ""),
            "sources": all_sources,
            "matched_keywords": []  # 稍後填入
        }
        merged.append(merged_item)
        used_indices.add(i)

    print(f"  去重後: {len(merged)} 則（合併 {len(news_items) - len(merged)} 則）")
    return merged


_NO_SPACE_SCRIPT = re.compile(r"[\u0e00-\u0e7f\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af\uf900-\ufaff]")


def local_keywords(kw) -> list:
    """keywords dict 裡 en 以外的語言（zh、ja、pt…）都算在地關鍵字。
    2026-10-27 前只讀 zh，Br 的 pt、Jp 的 ja 關鍵字從來沒比對過。"""
    if not isinstance(kw, dict):
        return []
    return [k for lang, v in kw.items() if lang != "en" for k in (v or []) if isinstance(k, str) and k.strip()]


def local_hit(kw: str, title: str, summary: str) -> bool:
    """中日韓泰文照原樣子字串比對；拼音文字要整詞、不分大小寫、至少 4 字（避免 TAM 這類品牌縮寫撞到一般詞）。"""
    if _NO_SPACE_SCRIPT.search(kw):
        return kw in title or kw in summary
    if len(kw) < 4:
        return False
    return re.search(r"(?<!\w)" + re.escape(kw) + r"(?!\w)", f"{title} {summary}", 0 if _mixed_case(kw) else re.I) is not None


_LONGER: dict = {}


def init_longer(keywords: dict):
    """在地關鍵字 → 包含它的更長關鍵字（藥物與適應症都算）。比對時最長詞優先：
    新聞的「退化性關節炎」不算命中「關節炎」、「腸躁症」不算「躁症」、「肺高血壓」不算「高血壓」。"""
    words = set()
    for e in keywords.get("indications", []) + keywords.get("drugs", []):
        words.update(local_keywords(e.get("keywords", {})))
    _LONGER.clear()
    for w in words:
        if _NO_SPACE_SCRIPT.search(w):
            longer = [w2 for w2 in words if w2 != w and w in w2]
            if longer:
                _LONGER[w] = longer


def inside_longer(kw: str, text: str) -> bool:
    """kw 在 text 的每一次出現都落在某個更長關鍵字裡面，就不算命中。"""
    longer = _LONGER.get(kw)
    if not longer:
        return False
    covered = set()
    for w2 in longer:
        for m in re.finditer(re.escape(w2), text):
            covered.update(range(m.start(), m.end()))
    for m in re.finditer(re.escape(kw), text):
        if not set(range(m.start(), m.end())) <= covered:
            return False
    return True


_DEPT = re.compile(r"(免疫|過敏)?(內|外)?科")


def only_department(kw: str, text: str) -> bool:
    """kw 每次出現後面都接「科」（風濕免疫科、腫瘤科、心臟內科）：講的是科別，不是疾病。"""
    occ = list(re.finditer(re.escape(kw), text))
    return bool(occ) and all(_DEPT.match(text, m.end()) for m in occ)


def narrow_links(related: list) -> list:
    """只留 L1–L4 的預測依據（與 news_links.CATEGORY_MAX_LEVEL 一致）。"""
    out = []
    for d in related:
        b = [x for x in d.get("basis", []) if _lvl(x.get("level")) <= 4]
        if b:
            out.append(dict(d, basis=b))
    return out


def _lvl(v) -> int:
    m = re.match(r"L(\d)", v or "")
    return int(m.group(1)) if m else 9


def _mixed_case(k: str) -> bool:
    """縮寫夾小寫（chILD、PH-ILD、mRNA 以外的 iPS…）：第二個字以後有大寫、又不是全大寫。這種詞照原樣大小寫比對，
    免得 chILD（兒童間質性肺病）撞到 child（2026-12-02 Us 一輪 12 則）。"""
    letters = [c for c in k if c.isalpha()]
    return any(c.isupper() for c in letters[1:]) and not all(c.isupper() for c in letters)


def en_hit(kw: str, text_lower: str, raw: str = "") -> bool:
    """2026-12-02：英文關鍵字改成整詞比對（前後不是英數字），至少 3 字。以前用子字串，
    英文站「iron」會對到 environment、「ace」對到 race。中文內文夾英文藥名（如「打Ozempic」）照樣對得到。
    全大寫的 4 字以內縮寫（ALL、COPD）要大小寫相符（比對原文 raw；Eu 站 2026-11-02 的做法），免得 ALL 撞到 all。"""
    k = (kw or "").strip()
    if len(k) < 3:
        return False
    if raw and ((k.isupper() and len(k) <= 4) or _mixed_case(k)):
        return re.search(r"(?<![A-Za-z0-9])" + re.escape(k) + r"(?![A-Za-z0-9])", raw) is not None
    k = k.lower()
    return re.search(r"(?<![a-z0-9])" + re.escape(k) + r"(?![a-z0-9])", text_lower) is not None


def ind_drug_links(ind: dict, drug_name_map: dict) -> tuple[list, list]:
    """2026-12-02：適應症關鍵字掛的藥分兩種（scripts/news_links.py 重算）：
    related_drugs＝預測適應症對上（basis 記是哪個預測、證據等級），original_drugs＝原適應症提到此詞（不是預測）。"""
    basis = ind.get("related_basis", {}) or {}
    rel = [{"slug": s, "name": drug_name_map.get(s, s), "url": drug_url(s), "basis": basis.get(s, [])}
           for s in ind.get("related_drugs", []) if drug_url(s)]
    rel_set = {d["slug"] for d in rel}
    org = [{"slug": s, "name": drug_name_map.get(s, s), "url": drug_url(s)}
           for s in ind.get("original_drugs", []) if drug_url(s) and s not in rel_set]
    return rel, org


def match_keywords(news_items: list[dict], keywords: dict) -> list[dict]:
    """對新聞進行關鍵字匹配"""
    drugs = keywords.get("drugs", [])
    indications = keywords.get("indications", [])

    # 建立藥物 slug -> name 的對照表
    drug_name_map = {d["slug"]: d["name"] for d in drugs}
    broad = keywords.get("broad_words", {}) or {}
    init_longer(keywords)

    matched_count = 0

    for item in news_items:
        text_to_search = f"{item['title']} {item.get('summary', '')}".lower()
        matches = []

        # 匹配藥物
        for drug in drugs:
            drug_name = drug["name"]
            drug_slug = drug["slug"]

            # 處理 keywords 可能是 list 或 dict 的情況
            drug_keywords = drug.get("keywords", [])
            if isinstance(drug_keywords, dict):
                en_keywords = drug_keywords.get("en", [])
            else:
                en_keywords = drug_keywords if isinstance(drug_keywords, list) else []

            # 英文關鍵字
            for kw in en_keywords:
                if en_hit(kw, text_to_search, f"{item['title']} {item.get('summary', '')}"):
                    matches.append({
                        "type": "drug",
                        "slug": drug_slug,
                        "keyword": kw,
                        "name": drug_name,
                        "url": drug["url"]
                    })
                    break  # 同一藥物只記錄一次

            # 在地關鍵字
            zh_keywords = local_keywords(drug_keywords)
            for kw in zh_keywords:
                if local_hit(kw, item["title"], item.get("summary", "")):
                    # 確保沒有重複
                    if not any(m["slug"] == drug_slug for m in matches):
                        matches.append({
                            "type": "drug",
                            "slug": drug_slug,
                            "keyword": kw,
                            "name": drug_name,
                            "url": drug["url"]
                        })
                    break

        # 匹配適應症
        for ind in indications:
            ind_name = ind["name"]

            related_drugs, original_drugs = ind_drug_links(ind, drug_name_map)

            # 處理 indication keywords 可能是 list 或 dict 的情況
            ind_keywords = ind.get("keywords", [])
            if isinstance(ind_keywords, dict):
                ind_en_keywords = ind_keywords.get("en", [])
                ind_zh_keywords = local_keywords(ind_keywords)
            else:
                ind_en_keywords = ind_keywords if isinstance(ind_keywords, list) else []
                ind_zh_keywords = []

            # 2026-12-02：先收這個條目所有命中的詞（英文整詞、在地詞做最長詞優先），再決定連結強度：
            # 只命中太寬的詞（keywords.json 的 broad_words）時只連 L1–L4 預測，病原體名稱不連原適應症
            hits = [kw for kw in ind_en_keywords if en_hit(kw, text_to_search, f"{item['title']} {item.get('summary', '')}")]
            hits += [kw for kw in ind_zh_keywords
                     if local_hit(kw, item["title"], item.get("summary", ""))
                     and not inside_longer(kw, f"{item['title']} {item.get('summary', '')}")
                     and not only_department(kw, f"{item['title']} {item.get('summary', '')}")]
            if hits:
                specific = [kw for kw in hits if kw not in broad]
                kw = (specific or hits)[0]
                rel, org = related_drugs, original_drugs
                if not specific:
                    rel = narrow_links(related_drugs)
                    if any(broad[k].get("kind") == "pathogen" for k in hits):
                        org = []
                # 確保同一關鍵字沒有重複（避免 "感冒" 同時出現在 "common cold" 和 "感冒" 兩個條目）
                if (rel or org) and not any(m.get("keyword") == kw and m["type"] == "indication" for m in matches):
                    matches.append({
                        "type": "indication",
                        "name": ind_name,
                        "keyword": kw,
                        "related_drugs": rel,
                        "original_drugs": org
                    })

        # keywords.json 只包含有相關藥物的關鍵字，無需再過濾
        item["matched_keywords"] = matches
        if matches:
            matched_count += 1

    print(f"  匹配到關鍵字: {matched_count} 則")
    return news_items


def generate_news_pages(matched_news: list[dict], keywords: dict):
    """產生 Jekyll 新聞頁面"""
    # 確保目錄存在
    NEWS_COLLECTION_DIR.mkdir(parents=True, exist_ok=True)

    # 清除舊頁面（先記下舊內容，內容沒變的頁沿用 last_modified_at）
    for old_file in NEWS_COLLECTION_DIR.glob("*.md"):
        _OLD_PAGES[old_file.name] = old_file.read_text(encoding="utf-8")
        old_file.unlink()

    # 載入完整的藥物資料（包含 original_indication 等）
    drugs_data_path = DOCS_DIR / "data" / "drugs.json"
    drugs_data = load_json(drugs_data_path) if drugs_data_path.exists() else {"drugs": []}
    # 各站 drugs.json 的 key 不一致（有的用 slug，有的用 drugbank_id），兩種都接受
    drugs_detail_map = {}
    for d in drugs_data.get("drugs", []):
        key = d.get("slug") or d.get("drugbank_id")
        if key:
            drugs_detail_map[str(key).lower()] = d

    # 載入搜尋索引（包含完整的預測適應症列表）
    search_index_path = DOCS_DIR / "data" / "search-index.json"
    search_index = load_json(search_index_path) if search_index_path.exists() else {"drugs": []}
    search_index_map = {d["slug"]: d for d in search_index.get("drugs", [])}

    # 建立藥物和適應症的新聞索引
    drug_news = {}  # slug -> [news_items]
    indication_news = {}  # name -> [news_items]

    for item in matched_news:
        if not item.get("matched_keywords"):
            continue

        for match in item["matched_keywords"]:
            if match["type"] == "drug":
                slug = match["slug"]
                if slug not in drug_news:
                    drug_news[slug] = []
                drug_news[slug].append(item)
            elif match["type"] == "indication":
                name = match["name"]
                if name not in indication_news:
                    indication_news[name] = []
                indication_news[name].append(item)
                # 也把新聞加到相關藥物（預測與原適應症兩種都算，頁面上分開標示依據）
                for related_drug in match.get("related_drugs", []) + match.get("original_drugs", []):
                    slug = related_drug.get("slug")
                    if slug:
                        if slug not in drug_news:
                            drug_news[slug] = []
                        # 避免重複加入同一則新聞
                        if item not in drug_news[slug]:
                            drug_news[slug].append(item)

    # 產生所有藥物新聞頁面（191 個全部生成）
    drugs_map = {d["slug"]: d for d in keywords.get("drugs", [])}
    drug_count = 0
    back_links = {}  # 藥物頁網址 -> [{url, title, count}]

    for drug in keywords.get("drugs", []):
        slug = drug["slug"]
        drug_info = drugs_map.get(slug, {})
        drug_detail = drugs_detail_map.get(str(slug).lower(), {})
        drug_search = search_index_map.get(slug, {})
        news_items = sorted(drug_news.get(slug, []), key=lambda x: x["published"], reverse=True)[:MAX_NEWS_PER_PAGE]
        if not news_items:
            write_news_redirect(slug)
            continue
        title = generate_drug_news_page(slug, drug_info, drug_detail, drug_search, news_items)
        drug_count += 1
        if news_items and drug_url(slug):
            back_links.setdefault(drug_url(slug), []).append({"url": f"/news/{slug}/", "title": title, "count": len(news_items)})

    # 產生適應症新聞頁面（只有匹配到新聞的）
    for name, items in indication_news.items():
        items = sorted(items, key=lambda x: x["published"], reverse=True)[:MAX_NEWS_PER_PAGE]
        ind_slug, title, rel = generate_indication_news_page(name, items, keywords)
        for s in sorted(rel):
            if drug_url(s):
                back_links.setdefault(drug_url(s), []).append({"url": f"/news/{ind_slug}/", "title": title, "count": len(items)})

    # 2026-10-27：藥物頁「相關新聞」回連，docs/_includes/footer_custom.html 讀這份；只收有新聞的頁、只收可收錄的藥物頁
    for u in back_links:
        back_links[u] = sorted(back_links[u], key=lambda x: -x["count"])[:10]
    (DOCS_DIR / "_data").mkdir(parents=True, exist_ok=True)
    save_json(dict(sorted(back_links.items())), DOCS_DIR / "_data" / "drug_news.json")

    print(f"  產生頁面: {drug_count} 藥物 + {len(indication_news)} 適應症")


def slugify(text: str) -> str:
    """將文字轉換為 URL-safe 的 slug"""
    # 移除特殊字符，保留英文字母、數字和連字號
    slug = re.sub(r"[^\w\s-]", "", text.lower())
    slug = re.sub(r"[\s_]+", "-", slug)
    return slug.strip("-")


_OLD_PAGES = {}  # 檔名 -> 清除前的舊內容


def write_news_page(path: Path, content: str):
    """2026-10-27：新聞頁補 last_modified_at（sitemap 的 lastmod 讀它；沒有的話 Jekyll 每次建置都填建置時間）。
    內容跟上次一樣就沿用舊日期，有變才用今天。"""
    old = _OLD_PAGES.get(path.name, "")
    m = re.search(r"^last_modified_at:\s*(\S+)\n", old, re.M)
    unchanged = m and old[:m.start()] + old[m.end():] == content
    day = m.group(1) if unchanged else datetime.now(timezone.utc).date().isoformat()
    path.write_text(content.replace("\n---\n", f"\nlast_modified_at: {day}\n---\n", 1), encoding="utf-8")


def write_news_redirect(slug: str):
    """2026-10-27：零新聞的藥不生新聞頁（用戶 2026-09-19 決定）。舊網址留轉址頁（不進 sitemap、不進站內搜尋），
    導向藥物頁；藥物頁不可收錄就導向新聞總覽。格式同 docs/_drugs 的舊 ID 轉址頁。"""
    target = drug_url(slug) or "/news/"
    (NEWS_COLLECTION_DIR / f"{slug}.md").write_text(f"""---
layout: id_redirect
permalink: /news/{slug}/
sitemap: false
search_exclude: true
nav_exclude: true
---
<!DOCTYPE html>
<html>
<meta charset="utf-8">
<title>Redirecting&hellip;</title>
<link rel="canonical" href="{{{{ site.url }}}}{target}">
<meta http-equiv="refresh" content="0; url={target}">
<script>location="{target}"</script>
<a href="{target}">{target}</a>
</html>
""", encoding="utf-8")


def news_basis(item: dict, slug: str) -> str:
    """2026-12-02：藥物新聞頁每則新聞下面寫出這則新聞跟本藥的對應依據（只用現有資料，不寫 AI 文字）。"""
    parts = []
    for m in item.get("matched_keywords", []):
        kw = m.get("keyword") or m.get("name", "")
        if m.get("type") == "drug" and m.get("slug") == slug:
            parts.append(f"「{kw}」→ {N['basis_drug']}" if LANG in ("zh", "ja") else f"“{kw}” → {N['basis_drug']}")
        elif m.get("type") == "indication":
            rel = next((d for d in m.get("related_drugs", []) if d.get("slug") == slug), None)
            if rel is not None:
                preds = ("、" if LANG in ("zh", "ja") else ", ").join(N["basis_pred"].format(ind=b.get("name", ""), lvl=b.get("level") or "—")
                                  for b in rel.get("basis", [])[:3]) or N["basis_pred"].format(ind=m.get("name", ""), lvl="—")
                parts.append((f"「{kw}」→ " if LANG in ("zh", "ja") else f"“{kw}” → ") + preds)
            elif any(d.get("slug") == slug for d in m.get("original_drugs", [])):
                parts.append((f"「{kw}」→ " if LANG in ("zh", "ja") else f"“{kw}” → ") + N["basis_orig"])
    seen, out = set(), []
    for x in parts:
        if x not in seen:
            seen.add(x); out.append(x)
    if not out:
        return ""
    sep = "；" if LANG in ("zh", "ja") else "; "
    return f'\n<span class="news-basis">{N["basis_h"]}：{sep.join(out)}</span>\n' if LANG in ("zh", "ja") else \
           f'\n<span class="news-basis">{N["basis_h"]}: {sep.join(out)}</span>\n'


def generate_drug_news_page(slug: str, drug_info: dict, drug_detail: dict, drug_search: dict, news_items: list[dict]):
    """產生藥物新聞頁面"""
    name = drug_info.get("name", slug)
    original_indication = drug_detail.get("original_indication", "")
    evidence_level = drug_detail.get("evidence_level", "")
    indications = drug_search.get("indications", [])

    # 收集有新聞的適應症（英文名 -> 在地關鍵字）
    matched_indications = {}
    for item in news_items:
        for match in item.get("matched_keywords", []):
            if match.get("type") == "indication":
                en_name = match.get("name", "")
                loc_keyword = match.get("keyword", en_name)
                matched_indications[en_name] = loc_keyword

    desc_indication = original_indication[:50] + "..." if len(original_indication) > 50 else original_indication
    # 2026-10-27：沒有原適應症資料時，description 拿掉「原適應症：」那一句，不留空欄位
    desc_fmt = N["desc_drug"] if desc_indication else re.sub(r"(?<=[.。}])\s*[^.。:：{}]*[:：]\s*\{ind\}[.。]?", "", N["desc_drug"])
    description = desc_fmt.format(name=name, ind=desc_indication, m=len(indications))
    page_title = N["title_news"].format(name=name)

    content = f"""---
layout: default
title: {json.dumps(page_title, ensure_ascii=False)}
parent: {NEWS_PARENT}
nav_exclude: true
description: {json.dumps(description, ensure_ascii=False)}
permalink: /news/{slug}/
---

# {page_title}

[{N["back"]}]({{{{ '/news/' | relative_url }}}})

---

<p class="key-answer" data-question="{N["q"].format(name=name)}">
{N["sum_drug"].format(name=name, n=len(news_items), m=len(indications))}
</p>

<div class="key-takeaway">
{N["take_drug"].format(name=name)}
</div>

<div class="drug-info-card">
<strong>{N["drug_info"]}</strong>
<ul>
"""

    if original_indication:
        content += f"<li><strong>{N['orig_ind']}</strong>: {original_indication}</li>\n"
    if evidence_level:
        content += f"<li><strong>{N['ev_level']}</strong>: {evidence_level}</li>\n"

    # 列出預測適應症（有新聞的標記顏色）
    if indications:
        content += f"<li><strong>{N['pred_ind_h'].format(m=len(indications))}</strong>:<ul>\n"
        for ind in indications:
            ind_name = ind.get("name", "")
            if ind_name in matched_indications:
                loc_keyword = matched_indications[ind_name]
                content += f'<li class="indication-matched">{ind_name}<span class="indication-tag">📰 {loc_keyword}</span></li>\n'
            else:
                content += f"<li>{ind_name}</li>\n"
        content += "</ul></li>\n"

    content += f"""</ul>
{report_link(slug, N["full_report"])}
</div>

## {N["rel_news_h"].format(n=len(news_items))}

"""

    if news_items:
        for item in sorted(news_items, key=lambda x: x["published"], reverse=True):
            try:
                dt = datetime.fromisoformat(item["published"])
                date_str = dt.strftime("%Y-%m-%d")
            except (ValueError, TypeError):
                date_str = N["unknown_date"]

            sources = item.get("sources", [])
            first_link = sources[0]["link"] if sources else "#"
            sources_html = " · ".join(
                f'[{s["name"]}]({s["link"]})'
                for s in sources
            )

            keyword_tags = []
            for match in item.get("matched_keywords", []):
                if match.get("type") == "indication":
                    loc_keyword = match.get("keyword", match.get("name", ""))
                    keyword_tags.append(f'<span class="news-indication-tag">{loc_keyword}</span>')
                elif match.get("type") == "drug":
                    keyword_tags.append(f'<span class="news-drug-tag">{match.get("name", "")}</span>')
            keyword_html = " ".join(keyword_tags) if keyword_tags else ""
            basis_html = news_basis(item, slug)

            content += f"""### [{item["title"]}]({first_link})

{date_str} {keyword_html}
{basis_html}
{N["source"]}: {sources_html}

---

"""
    else:
        content += N["no_news"] + "\n\n"

    content += f"""
<div class="disclaimer">
<strong>{N["disc_label"]}</strong>: {N["disc_body"]}
</div>

<style>
.indication-matched {{
  background: #fff3e0;
  padding: 4px 8px;
  border-radius: 4px;
  border-left: 3px solid #ff9800;
}}
.indication-tag {{
  display: inline-block;
  background: #ff9800;
  color: white;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 0.8em;
  margin-left: 8px;
}}
.news-indication-tag {{
  display: inline-block;
  background: #ff9800;
  color: white;
  padding: 2px 10px;
  border-radius: 12px;
  font-size: 0.85em;
  margin-left: 4px;
}}
.news-basis {{
  display: block;
  font-size: 0.9em;
  color: #555;
}}
.news-drug-tag {{
  display: inline-block;
  background: #1565c0;
  color: white;
  padding: 2px 10px;
  border-radius: 12px;
  font-size: 0.85em;
  margin-left: 4px;
}}
</style>
"""

    # 寫入檔案
    write_news_page(NEWS_COLLECTION_DIR / f"{slug}.md", content)
    return page_title


def generate_indication_news_page(name: str, news_items: list[dict], keywords: dict):
    """產生適應症新聞頁面"""
    slug = slugify(name)

    # 從新聞項目中找出在地語言關鍵字
    loc_keyword = name
    for item in news_items:
        for match in item.get("matched_keywords", []):
            if match.get("type") == "indication" and match.get("name") == name:
                if match.get("keyword"):
                    loc_keyword = match["keyword"]
                    break
        if loc_keyword != name:
            break

    related_drugs, original_drugs = set(), set()
    for ind in keywords.get("indications", []):
        if ind["name"] == name:
            related_drugs.update(ind.get("related_drugs", []))
            original_drugs.update(s for s in ind.get("original_drugs", []) if s not in related_drugs)
            break

    drugs_map = {d["slug"]: d for d in keywords.get("drugs", [])}

    # 標題：優先使用在地關鍵字，括號內顯示原名
    # 2026-12-02：synonyms.json 的內部鍵（_generic_cancer、_heart_disease）不顯示在標題（網址不變）
    internal = bool(re.fullmatch(r"[a-z]+(_[a-z]+)+", name or ""))
    display_title = loc_keyword if internal else (f"{loc_keyword} ({name})" if loc_keyword != name else name)

    all_drugs = related_drugs | original_drugs
    description = N["desc_ind"].format(title=display_title, n=len(news_items), m=len(all_drugs))
    page_title = N["title_news"].format(name=display_title)

    content = f"""---
layout: default
title: {json.dumps(page_title, ensure_ascii=False)}
parent: {NEWS_PARENT}
nav_exclude: true
description: {json.dumps(description, ensure_ascii=False)}
permalink: /news/{slug}/
---

# {page_title}

[{N["back"]}]({{{{ '/news/' | relative_url }}}})

---

<p class="key-answer" data-question="{N["q"].format(name=display_title)}">
{N["sum_ind"].format(title=display_title, n=len(news_items), m=len(all_drugs))}
</p>

<div class="key-takeaway">
{N["take_ind"].format(kw=loc_keyword, proj=PROJECT_NAME)}
</div>

"""

    # 2026-12-02：預測適應症相關、原適應症提及分開列（以前一律寫成「預測適應症可能相關」）
    for group, head, intro in ((related_drugs, N["pred_drugs"], N["pred_drugs_p"]),
                               (original_drugs, N["orig_drugs"], N["orig_drugs_p"])):
        links = []
        for drug_slug in sorted(group):
            _u = drug_url(drug_slug)
            if _u:
                drug_name = drugs_map.get(drug_slug, {}).get("name", drug_slug)
                links.append(f'<li><a href="{{{{ \'{_u}\' | relative_url }}}}">{drug_name}</a></li>\n')
        if links:
            content += f"""<div class="related-drugs-card">
<strong>{head}</strong>
<p>{intro}</p>
<ul>
""" + "".join(links) + "</ul>\n</div>\n\n"

    content += f"""## {N["rel_news_h"].format(n=len(news_items))}

"""

    for item in sorted(news_items, key=lambda x: x["published"], reverse=True):
        try:
            dt = datetime.fromisoformat(item["published"])
            date_str = dt.strftime("%Y-%m-%d")
        except (ValueError, TypeError):
            date_str = N["unknown_date"]

        sources = item.get("sources", [])
        first_link = sources[0]["link"] if sources else "#"
        sources_html = " · ".join(
            f'[{s["name"]}]({s["link"]})'
            for s in sources
        )

        content += f"""### [{item["title"]}]({first_link})

{date_str}

{N["source"]}: {sources_html}

---

"""

    content += f"""
<div class="disclaimer">
<strong>{N["disc_label"]}</strong>: {N["disc_body"]}
</div>
"""

    write_news_page(NEWS_COLLECTION_DIR / f"{slug}.md", content)
    return slug, page_title, all_drugs


def _index_kw(k):
    """T-302：索引裡的 slug 也用頁面實際網址的 slug（舊 ID、轉址、noindex 不外露）。"""
    k = dict(k)
    if k.get("type") == "drug":
        u = drug_url(k.get("slug")) or drug_url(re.sub(r"[\W_]+", "_", str(k.get("name", ""))).strip("_"))
        k.pop("slug", None); k.pop("url", None)
        if u:
            k["slug"], k["url"] = u.strip("/").split("/")[-1], u
    # 前端（docs/news.md）只用 related_drugs 的 slug、name；依據（basis）與原適應症藥物只給頁面用，不放進索引
    k.pop("original_drugs", None)
    if k.get("related_drugs"):
        k["related_drugs"] = [{x: v for x, v in dict(r, slug=drug_url_slug(r["slug"])).items() if x != "basis"}
                              for r in k["related_drugs"] if drug_url_slug(r.get("slug"))]
    return k


def generate_news_index(matched_news: list[dict]):
    """產生前端用的新聞索引 JSON"""
    # 只保留有匹配關鍵字的新聞
    indexed_news = [
        {
            "id": item["id"],
            "title": item["title"],
            "published": item["published"],
            "sources": item["sources"],
            "keywords": [_index_kw(k) for k in item["matched_keywords"]]
        }
        for item in matched_news
        if item.get("matched_keywords")
    ]

    output = {
        "generated": datetime.now(timezone.utc).isoformat(),
        "count": len(indexed_news),
        "news": indexed_news
    }

    output_path = DOCS_DIR / "data" / "news-index.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    save_json(output, output_path)
    print(f"  產生索引: {output_path}")


_PREV_MATCHES = {}  # 新聞 id -> 上次的 matched_keywords


def carry_over_matched(news_items: list[dict]) -> list[dict]:
    """2026-11-02：沿用上次已配對、仍在保留天數內的新聞。
    Google News 每次回傳的條目與摘要都會換（摘要是 500 字截斷的群集），同一則新聞時有時無、時配時不配，
    新聞頁就在「有內容／轉址」之間來回翻（EuTxGNN 10-28..11-01 有 399 頁翻面、327 頁翻兩次以上）。
    放在去重之後，舊條目不再重跑標題清理；id 或任一來源連結已在本次結果裡的就不重複加。"""
    prev_path = DATA_DIR / "matched_news.json"
    if not prev_path.exists():
        return news_items
    try:
        prev = load_json(prev_path).get("news", [])
    except Exception as e:
        print(f"  警告: 無法載入上次 matched_news.json - {e}")
        return news_items
    for n in prev:
        if n.get("id") and n.get("matched_keywords"):
            # 只沿用以現行比對規則在上次存下的標題摘要裡仍對得到的配對（以前子字串比對的誤配不帶過來；Es 等站 2026-11-02 的做法）
            t, sm = n.get("title", ""), n.get("summary", "")
            _PREV_MATCHES[n["id"]] = [m for m in n["matched_keywords"]
                                      if en_hit(m.get("keyword", ""), f"{t} {sm}".lower(), f"{t} {sm}")
                                      or local_hit(m.get("keyword", ""), t, sm)]
    seen_ids = {n.get("id") for n in news_items}
    seen_links = {s.get("link") for n in news_items for s in n.get("sources", [])}
    kept = []
    for n in prev:
        if not n.get("matched_keywords") or n.get("id") in seen_ids:
            continue
        if any(s.get("link") in seen_links for s in n.get("sources", [])):
            continue
        kept.append({k: v for k, v in n.items() if k != "matched_keywords"})
    kept = filter_old_news(kept)
    print(f"  沿用上次已配對: {len(kept)} 則")
    return news_items + kept


def sticky_matches(news_items: list[dict], keywords: dict):
    """2026-11-02：同一則新聞上次配到、這次因摘要換掉而沒配到的，沿用上次的配對；
    但關鍵字已從 keywords.json 拿掉的不沿用（改關鍵字仍會生效）。"""
    valid = set()
    for kind, key, items in (("drug", "slug", keywords.get("drugs", [])), ("indication", "name", keywords.get("indications", []))):
        for e in items:
            kw = e.get("keywords", [])
            words = [w for v in kw.values() for w in (v or [])] if isinstance(kw, dict) else list(kw or [])
            for w in words:
                if isinstance(w, str):
                    valid.add((kind, e.get(key), w))
    ind_by_name = {e.get("name"): e for e in keywords.get("indications", [])}
    broad = keywords.get("broad_words", {}) or {}
    drug_names = {d["slug"]: d["name"] for d in keywords.get("drugs", [])}
    added = 0
    for item in news_items:
        old = _PREV_MATCHES.get(item.get("id"))
        if not old:
            continue
        cur = item.setdefault("matched_keywords", [])
        have = {(m["type"], m.get("slug") or m.get("name")) for m in cur}
        for m in old:
            ident = m.get("slug") if m.get("type") == "drug" else m.get("name")
            if (m.get("type"), ident) in have or (m.get("type"), ident, m.get("keyword")) not in valid:
                continue
            if m.get("type") == "drug" and not drug_url(ident):
                continue
            if m.get("type") == "indication":
                # 2026-12-02：藥物連結用現行 keywords.json 重算，不沿用上次的（上次可能是已修掉的誤連）；
                # 太寬的詞同樣只連 L1–L4、病原體不連原適應症；這次文字裡被更長關鍵字蓋住的不沿用
                kw = m.get("keyword", "")
                _t = f"{item.get('title', '')} {item.get('summary', '')}"
                if inside_longer(kw, _t) or only_department(kw, _t):
                    continue
                rel, org = ind_drug_links(ind_by_name.get(ident, {}), drug_names)
                if kw in broad:
                    rel = narrow_links(rel)
                    if broad[kw].get("kind") == "pathogen":
                        org = []
                if not rel and not org:
                    continue
                m = dict(m, related_drugs=rel, original_drugs=org)
            cur.append(m)
            have.add((m["type"], ident))
            added += 1
    print(f"  沿用上次配對: {added} 筆")


def main():
    print("處理新聞資料...")

    # 1. 載入所有來源
    print("\n載入來源檔案:")
    all_news = load_all_sources()
    print(f"  總計: {len(all_news)} 則")

    # 2. 過濾舊新聞
    print("\n過濾舊新聞:")
    all_news = filter_old_news(all_news)

    # 3. 去重
    print("\n跨站去重:")
    all_news = deduplicate_news(all_news)
    all_news = carry_over_matched(all_news)

    # 4. 載入關鍵字並匹配
    print("\n關鍵字匹配:")
    keywords = load_json(DATA_DIR / "keywords.json")
    drug_count = keywords.get('drug_count', len(keywords.get('drugs', [])))
    indication_count = keywords.get('indication_count', len(keywords.get('indications', [])))
    print(f"  關鍵字: {drug_count} 藥物 + {indication_count} 適應症")
    all_news = match_keywords(all_news, keywords)
    sticky_matches(all_news, keywords)

    # 5. 輸出 matched_news.json
    output = {
        "last_updated": datetime.now(timezone.utc).isoformat(),
        "total_count": len(all_news),
        "matched_count": sum(1 for n in all_news if n.get("matched_keywords")),
        "news": all_news
    }
    # 存檔不帶藥物連結（下次由 sticky_matches 依當時的 keywords.json 重算），檔案才不會因依據欄位膨脹
    slim = dict(output, news=[dict(n, matched_keywords=[{x: v for x, v in m.items() if x not in ("related_drugs", "original_drugs")}
                                                        for m in n.get("matched_keywords", [])]) for n in all_news])
    save_json(slim, DATA_DIR / "matched_news.json")
    print(f"\n輸出: {DATA_DIR / 'matched_news.json'}")

    # 6. 產生頁面
    print("\n產生 Jekyll 頁面:")
    generate_news_pages(all_news, keywords)

    # 7. 產生索引
    generate_news_index(all_news)

    print("\n完成！")


if __name__ == "__main__":
    main()
