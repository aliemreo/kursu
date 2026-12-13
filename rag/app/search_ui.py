"""Simple local web UI to try the retrieval (Step 3): question, filters, result cards. Search only, no generated answer.

Run (WSL venv):  python app/search_ui.py      then open http://127.0.0.1:7860 in the Windows browser.
Bound to 127.0.0.1 only (README step 7: no public hosting until decided).
"""
import html
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from retrieval import Retriever  # noqa: E402  (also sets HF_HUB_OFFLINE via common)

import gradio as gr  # noqa: E402

SIDES = {"Hepsi": None, "İktidar (government)": "government", "Muhalefet (opposition)": "opposition",
         "Diğer (other)": "other"}
SIDE_TR = {"government": ("İktidar", "#1f6feb"), "opposition": ("Muhalefet", "#d1242f"), "other": ("Diğer", "#6e7781")}
EXAMPLES = ["2016 asgari ücret artışında hangi gerekçeler öne sürüldü?",
            "İstanbul Sözleşmesi'nden çekilme kararı",
            "Suriyeli sığınmacıların geri dönüşü",
            "Cumhurbaşkanlığı hükümet sistemine geçiş için anayasa değişikliği",
            "kıdem tazminatının fona devredilmesi",
            "şehir hastaneleri kamu özel ortaklığı",
            "Kanal İstanbul",
            "fındık fiyatları"]
CSS = """
.card {border:1px solid var(--border-color-primary); border-radius:10px; padding:12px 14px; margin:10px 0;
       background: var(--background-fill-secondary);}
.meta {font-size:0.92em; margin-bottom:6px;}
.badge {color:#fff; border-radius:6px; padding:1px 8px; font-size:0.85em; margin-right:6px;}
.score {float:right; font-family:monospace; opacity:0.75;}
.snip {line-height:1.5;}
.ids {font-family:monospace; font-size:0.8em; opacity:0.7; margin-top:6px;}
.bar {display:flex; height:12px; border-radius:6px; overflow:hidden; margin:6px 0 2px 0;}
details summary {cursor:pointer; margin-top:6px; opacity:0.85;}
"""

print("Modeller yükleniyor (15-20 sn)...", flush=True)
RET = Retriever()
TOPICS = ["Hepsi"] + sorted(RET.meta.topic_tr.dropna().unique().tolist())


def side_bar(counts, n):
    parts = []
    for side in ("government", "opposition", "other"):
        c = counts.get(side, 0)
        if c:
            label, color = SIDE_TR[side]
            parts.append(f'<div style="width:{100 * c / n:.0f}%; background:{color}" title="{label}: {c}"></div>')
    legend = " · ".join(f"{SIDE_TR[s][0]}: {counts.get(s, 0)}" for s in ("government", "opposition", "other"))
    return f'<div class="bar">{"".join(parts)}</div><div style="font-size:0.9em">{legend}</div>'


def card(n, r):
    label, color = SIDE_TR.get(r.side, ("?", "#6e7781"))
    score = f"rerank {r.rerank_score:.3f}" if r.rerank_score is not None else f"rrf {r.rrf:.4f}"
    ranks = f"BM25 #{r.bm25_rank or '–'} · dense #{r.dense_rank or '–'}"
    text = html.escape(r.text)
    snippet = html.escape(r.text[:350]) + ("…" if len(r.text) > 350 else "")
    return f"""<div class="card">
<div class="meta"><b>{n}. {html.escape(r.speaker_name)}</b> ({html.escape(r.party)})
 <span class="badge" style="background:{color}">{label}</span> {r.date} · {html.escape(r.topic_tr)}
 <span class="score">{score} · {ranks}</span></div>
<div class="snip">{snippet}</div>
<details><summary>Parçanın tamamı ({r.word_count if 'word_count' in r._fields else len(r.text.split())} kelime)</summary>
<div class="snip" style="white-space:pre-wrap; margin-top:6px">{text}</div></details>
<div class="ids">{r.chunk_id} · paragraflar: {html.escape(", ".join(r.para_ids))}</div>
</div>"""


def search(question, date_from, date_to, side, topic, k, rerank):
    question = (question or "").strip()
    if not question:
        return "Bir soru yazın.", ""
    filters = {}
    if date_from:
        filters["date_from"] = str(date_from)[:10]
    if date_to:
        filters["date_to"] = str(date_to)[:10]
    if SIDES.get(side):
        filters["side"] = SIDES[side]
    if topic and topic != "Hepsi":
        filters["topic"] = topic
    t0 = time.perf_counter()
    res, t = RET.search(question, k=int(k), rerank=rerank, **filters)
    total = (time.perf_counter() - t0) * 1000
    if res.empty:
        return "Sonuç bulunamadı. Filtreleri gevşetmeyi deneyin.", ""
    pl = RET.placement()
    fb = f" · ⚠ GPU dolu olduğu için CPU'ya geçildi ({len(pl['fallbacks'])})" if pl["fallbacks"] else ""
    summary = (f"**{len(res)} sonuç** · {total:.0f} ms (embed {t['embed']:.0f} · dense {t['dense']:.0f} · "
               f"BM25 {t['bm25']:.0f} · rerank {t['rerank']:.0f}) · reranker: {pl['reranker'].upper()}, "
               f"embedder: {pl['embedder'].upper()}{fb}")
    counts = res.side.value_counts().to_dict()
    body = side_bar(counts, len(res)) + "".join(card(n, r) for n, r in enumerate(res.itertuples(), 1))
    return summary, body


with gr.Blocks(title="Kürsü araştırma: arama testi") as demo:
    gr.Markdown("## Kürsü araştırma: arama testi\n"
                "TBMM tutanaklarında (ParlaMint-TR 5.0, CC BY 4.0) hibrit arama: BM25 + anlamsal arama + yeniden sıralama. "
                "**Yalnızca arama**; özet ve kaynaklı cevap 5. adımda gelecek. Kapsam: **Haziran 2011 – Kasım 2022**.")
    with gr.Row():
        question = gr.Textbox(label="Soru", placeholder="ör. 2016 asgari ücret artışında hangi gerekçeler öne sürüldü?",
                              scale=5, autofocus=True)
        btn = gr.Button("Ara", variant="primary", scale=1)
    with gr.Accordion("Filtreler", open=False):
        with gr.Row():
            date_from = gr.Textbox(label="Başlangıç tarihi (YYYY-AA-GG)", placeholder="2016-01-01")
            date_to = gr.Textbox(label="Bitiş tarihi (YYYY-AA-GG)", placeholder="2016-12-31")
            side = gr.Dropdown(list(SIDES), value="Hepsi", label="Taraf")
            topic = gr.Dropdown(TOPICS, value="Hepsi", label="Konu")
        with gr.Row():
            k = gr.Slider(5, 30, value=10, step=1, label="Sonuç sayısı")
            rerank = gr.Checkbox(value=True, label="Yeniden sıralama (reranker)")
    gr.Examples(EXAMPLES, inputs=question, label="Örnek sorular")
    summary = gr.Markdown()
    results = gr.HTML()
    inputs = [question, date_from, date_to, side, topic, k, rerank]
    btn.click(search, inputs, [summary, results])
    question.submit(search, inputs, [summary, results])

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860, share=False, css=CSS, inbrowser=False)
