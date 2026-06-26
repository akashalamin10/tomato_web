"""SAGE-Tomato — Results Page"""
import streamlit as st

st.set_page_config(page_title="Results | SAGE-Tomato", page_icon="📊", layout="wide", initial_sidebar_state="collapsed")

def load_css():
    with open("static/css/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
load_css()

st.markdown("""
<div class="app-header">
  <div class="header-left">
    <div class="logo-mark">🍅</div>
    <div class="header-titles">
      <h1 class="app-title">SAGE-Tomato</h1>
      <p class="app-subtitle">Experimental Results & Performance Metrics</p>
    </div>
  </div>
  <div class="header-right">
    <div class="stat-chip"><span class="stat-val">99.51%</span><span class="stat-lbl">Top Accuracy</span></div>
    <div class="stat-chip"><span class="stat-val">18</span><span class="stat-lbl">Metrics</span></div>
  </div>
</div>
<div class="model-bar">
  <a href="/" style="text-decoration:none;"><span class="model-pill sage">🏠 Home</span></a>
  <a href="/About" style="text-decoration:none;"><span class="model-pill efficientnet">📖 About</span></a>
  <span class="model-pill densenet" style="opacity:0.5;">📊 Results (current)</span>
  <a href="/Disease_Guide" style="text-decoration:none;"><span class="model-pill resnet">🌿 Disease Guide</span></a>
</div>
""", unsafe_allow_html=True)

# ── Individual Baseline Results ────────────────────────────────────────────────
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<h3 class="section-title">📊 Phase 1 — Individual Baseline Models</h3>', unsafe_allow_html=True)
st.markdown('<p class="section-desc">All 4 backbone models trained with gradual unfreezing, discriminative LRs, class-weighted loss, and early stopping on val Macro-F1.</p>', unsafe_allow_html=True)

baseline_data = [
    ("EfficientNet-B4", "98.70%", "98.72%", "0.9856", "0.9856", "0.9999", "0.0130", "0.0331", "39", "#4C72B0"),
    ("DenseNet-121",    "99.51%", "99.51%", "0.9945", "0.9945", "1.0000", "0.0049", "0.0173", "60", "#55A868"),
    ("ResNet-50",       "97.22%", "97.25%", "0.9691", "0.9691", "0.9994", "0.0278", "0.0768", "60", "#C44E52"),
    ("Swin-Tiny",       "99.51%", "99.51%", "0.9945", "0.9945", "0.9999", "0.0049", "0.0287", "25", "#8172B2"),
]

headers = ["Model","Accuracy","Macro F1","MCC","Kappa","ROC-AUC","Hamming↓","Log Loss↓","Epochs"]
th = "".join(f'<th style="padding:10px 14px;background:#1B4332;color:#fff;font-size:0.78rem;text-align:left;">{h}</th>' for h in headers)
rows = ""
for r in baseline_data:
    color = r[-1]
    rows += f'<tr style="border-bottom:1px solid #F0F4F0;">'
    rows += f'<td style="padding:10px 14px;font-weight:700;color:{color};">● {r[0]}</td>'
    for v in r[1:-1]:
        rows += f'<td style="padding:10px 14px;font-size:0.875rem;color:#334155;">{v}</td>'
    rows += '</tr>'

st.markdown(f'<table style="width:100%;border-collapse:collapse;font-size:0.875rem;"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── Ensemble Results ───────────────────────────────────────────────────────────
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<h3 class="section-title">🔀 Phase 2 — Ensemble Fusion Strategies</h3>', unsafe_allow_html=True)
st.markdown('<p class="section-desc">Three fusion strategies compared on the same 1,618 test images using the 4 trained checkpoints.</p>', unsafe_allow_html=True)

ens_data = [
    ("Soft Voting",          "99.44%","99.45%","0.9938","0.9938","1.0000","0.0056","0.0192","#4C72B0"),
    ("Confidence-Weighted",  "99.51%","99.51%","0.9945","0.9945","1.0000","0.0049","0.0174","#55A868"),
    ("Hard Voting (Majority)","99.44%","99.45%","0.9938","0.9938","1.0000","0.0056","0.0192","#C44E52"),
]
e_headers = ["Strategy","Accuracy","Macro F1","MCC","Kappa","ROC-AUC","Hamming↓","Log Loss↓"]
eth = "".join(f'<th style="padding:10px 14px;background:#1B4332;color:#fff;font-size:0.78rem;text-align:left;">{h}</th>' for h in e_headers)
erows = ""
for r in ens_data:
    color = r[-1]
    erows += '<tr style="border-bottom:1px solid #F0F4F0;">'
    erows += f'<td style="padding:10px 14px;font-weight:700;color:{color};">{r[0]}</td>'
    for v in r[1:-1]:
        erows += f'<td style="padding:10px 14px;font-size:0.875rem;color:#334155;">{v}</td>'
    erows += '</tr>'
st.markdown(f'<table style="width:100%;border-collapse:collapse;font-size:0.875rem;"><thead><tr>{eth}</tr></thead><tbody>{erows}</tbody></table>', unsafe_allow_html=True)
st.markdown('<p style="font-size:0.8rem;color:#64748B;margin-top:10px;">💡 Key finding: Confidence-weighted voting beats soft/hard voting on all metrics — motivating the learned SAGE gate.</p>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── SAGE Gate Results ──────────────────────────────────────────────────────────
st.markdown('<div class="section-card" style="border-top:4px solid #1B4332;background:linear-gradient(135deg,#F0FAF4,#FAFAFA);">', unsafe_allow_html=True)
st.markdown('<h3 class="section-title">⭐ Phase 3 — SAGE Gate (Primary Novelty)</h3>', unsafe_allow_html=True)
st.markdown('<p class="section-desc">Learned MLP gating network trained on train-set softmax probabilities. Two variants compared.</p>', unsafe_allow_html=True)

gate_data = [
    ("SAGE-Gate Standard (128)", "99.51%","99.51%","0.9945","0.9945","1.0000","0.0049","~0.017","#1B4332"),
    ("SAGE-Gate Large (256)",    "99.51%","99.51%","0.9945","0.9945","1.0000","0.0049","~0.017","#2D6A4F"),
]
gth = "".join(f'<th style="padding:10px 14px;background:#1B4332;color:#fff;font-size:0.78rem;text-align:left;">{h}</th>' for h in e_headers)
grows = ""
for r in gate_data:
    color = r[-1]
    grows += '<tr style="border-bottom:1px solid #E8EDE8;background:#fff;">'
    grows += f'<td style="padding:10px 14px;font-weight:700;color:{color};">{r[0]}</td>'
    for v in r[1:-1]:
        grows += f'<td style="padding:10px 14px;font-size:0.875rem;color:#334155;font-weight:600;">{v}</td>'
    grows += '</tr>'
st.markdown(f'<table style="width:100%;border-collapse:collapse;font-size:0.875rem;"><thead><tr>{gth}</tr></thead><tbody>{grows}</tbody></table>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── XAI Results ───────────────────────────────────────────────────────────────
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<h3 class="section-title">🗺️ Phase 4 — XAI & Saliency Consensus Score</h3>', unsafe_allow_html=True)

xai_cols = st.columns(3)
xai_stats = [
    ("Mean SCS", "0.3671", "Across 300 stratified test images (30/class)", "#1B4332"),
    ("Pearson r", "-0.454", "SCS vs gate entropy (disease classes, p<0.0001)", "#E74C3C"),
    ("Spearman r", "-0.424", "Non-parametric correlation, p<0.0001, n=270", "#4C72B0"),
]
for col, (label, val, desc, color) in zip(xai_cols, xai_stats):
    with col:
        st.markdown(f"""
        <div style="background:{color}11;border:2px solid {color};border-radius:12px;
                    padding:20px;text-align:center;">
          <div style="font-size:0.75rem;color:#64748B;text-transform:uppercase;
                      letter-spacing:0.5px;margin-bottom:6px;">{label}</div>
          <div style="font-family:'Sora',sans-serif;font-size:2rem;font-weight:800;
                      color:{color};">{val}</div>
          <div style="font-size:0.78rem;color:#64748B;margin-top:6px;line-height:1.4;">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown('<br>', unsafe_allow_html=True)

xai_table = [
    ("Bacterial spot",      "0.2421","0.4744","High entropy, low spatial agreement"),
    ("Early blight",        "0.3664","0.3602","Moderate entropy and SCS"),
    ("Late blight",         "0.4404","0.3520","Good spatial agreement"),
    ("Leaf Mold",           "0.4275","0.2839","Good agreement, low entropy"),
    ("Septoria leaf spot",  "0.3014","0.4861","Highest entropy — hardest class"),
    ("Spider mites",        "0.3669","0.1075","Low entropy, moderate SCS"),
    ("Target Spot",         "0.3449","0.2518","Moderate both"),
    ("Yellow Curl Virus",   "0.5132","0.0315","Best SCS, lowest entropy"),
    ("Mosaic virus",        "0.3984","0.3154","Moderate both"),
    ("Healthy",             "0.2692","0.0219","Low entropy (easy class), low SCS"),
]
xth = "".join(f'<th style="padding:9px 12px;background:#1B4332;color:#fff;font-size:0.78rem;text-align:left;">{h}</th>'
              for h in ["Class","Mean SCS","Gate Entropy","Interpretation"])
xrows = ""
for r in xai_table:
    scs_v = float(r[1])
    ent_v = float(r[2])
    scs_color = "#27AE60" if scs_v >= 0.42 else ("#E67E22" if scs_v >= 0.32 else "#E74C3C")
    ent_color = "#E74C3C" if ent_v >= 0.40 else ("#E67E22" if ent_v >= 0.20 else "#27AE60")
    xrows += f'''<tr style="border-bottom:1px solid #F0F4F0;">
      <td style="padding:9px 12px;font-weight:600;font-size:0.85rem;">{r[0]}</td>
      <td style="padding:9px 12px;font-weight:700;color:{scs_color};">{r[1]}</td>
      <td style="padding:9px 12px;font-weight:700;color:{ent_color};">{r[2]}</td>
      <td style="padding:9px 12px;font-size:0.8rem;color:#64748B;">{r[3]}</td>
    </tr>'''
st.markdown(f'<table style="width:100%;border-collapse:collapse;margin-top:12px;"><thead><tr>{xth}</tr></thead><tbody>{xrows}</tbody></table>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── Per-Class Classification ───────────────────────────────────────────────────
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<h3 class="section-title">📋 Per-Class Classification Report — SAGE Gate (Test Set)</h3>', unsafe_allow_html=True)

per_class = [
    ("Bacterial spot",     "0.9821","1.0000","0.9910","165"),
    ("Early blight",       "0.9938","0.9815","0.9876","162"),
    ("Late blight",        "0.9819","0.9939","0.9879","164"),
    ("Leaf Mold",          "1.0000","1.0000","1.0000","162"),
    ("Septoria leaf spot", "1.0000","1.0000","1.0000","164"),
    ("Spider mites",       "0.9939","1.0000","0.9970","164"),
    ("Target Spot",        "1.0000","1.0000","1.0000","165"),
    ("Yellow Curl Virus",  "1.0000","0.9758","0.9877","165"),
    ("Mosaic virus",       "1.0000","1.0000","1.0000","143"),
    ("Healthy",            "1.0000","1.0000","1.0000","164"),
    ("macro avg",          "0.9952","0.9951","0.9951","1618"),
]
pcth = "".join(f'<th style="padding:9px 12px;background:#1B4332;color:#fff;font-size:0.78rem;">{h}</th>'
               for h in ["Class","Precision","Recall","F1-Score","Support"])
pcrows = ""
for r in per_class:
    is_avg = r[0] == "macro avg"
    bg = "#F0FAF4" if is_avg else "transparent"
    fw = "700" if is_avg else "400"
    f1v = float(r[3])
    f1c = "#27AE60" if f1v >= 0.99 else ("#E67E22" if f1v >= 0.97 else "#E74C3C")
    pcrows += f'<tr style="border-bottom:1px solid #F0F4F0;background:{bg};font-weight:{fw};">'
    pcrows += f'<td style="padding:9px 12px;font-size:0.85rem;">{r[0]}</td>'
    for v in r[1:3]:
        pcrows += f'<td style="padding:9px 12px;text-align:center;font-size:0.85rem;">{v}</td>'
    pcrows += f'<td style="padding:9px 12px;text-align:center;font-weight:700;color:{f1c};">{r[3]}</td>'
    pcrows += f'<td style="padding:9px 12px;text-align:center;font-size:0.85rem;">{r[4]}</td>'
    pcrows += '</tr>'
st.markdown(f'<table style="width:100%;border-collapse:collapse;"><thead><tr>{pcth}</tr></thead><tbody>{pcrows}</tbody></table>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div class="app-footer">
  <div class="footer-content">
    <div class="footer-brand"><span style="font-size:1.5rem;">🍅</span><span class="footer-title">SAGE-Tomato</span></div>
    <div class="footer-info"><span>MSc Thesis · Daffodil International University</span><span class="footer-dot">·</span><span>Akash Al Amin</span></div>
    <div class="footer-note">For research purposes only.</div>
  </div>
</div>
""", unsafe_allow_html=True)
