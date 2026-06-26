"""
SAGE-Tomato — About Page
Research background, model architecture, metrics, and team info.
"""

import streamlit as st

st.set_page_config(
    page_title="About | SAGE-Tomato",
    page_icon="🍅",
    layout="wide",
    initial_sidebar_state="collapsed"
)

def load_css():
    with open("static/css/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# ── HEADER ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="app-header">
  <div class="header-left">
    <div class="logo-mark">🍅</div>
    <div class="header-titles">
      <h1 class="app-title">SAGE-Tomato</h1>
      <p class="app-subtitle">About the Research</p>
    </div>
  </div>
  <div class="header-right">
    <div class="stat-chip"><span class="stat-val">Q1</span><span class="stat-lbl">Journal Target</span></div>
    <div class="stat-chip"><span class="stat-val">MSc</span><span class="stat-lbl">Thesis</span></div>
    <div class="stat-chip"><span class="stat-val">XAI</span><span class="stat-lbl">Explainable AI</span></div>
  </div>
</div>
<div class="model-bar">
  <a href="/" style="text-decoration:none;"><span class="model-pill sage">🏠 Home / Classifier</span></a>
  <span class="model-pill efficientnet" style="opacity:0.5;">📖 About (current)</span>
  <a href="/Results" style="text-decoration:none;"><span class="model-pill densenet">📊 Results</span></a>
  <a href="/Disease_Guide" style="text-decoration:none;"><span class="model-pill resnet">🌿 Disease Guide</span></a>
</div>
""", unsafe_allow_html=True)

# ── TITLE ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-card" style="background:linear-gradient(135deg,#F0FAF4,#FAFAFA);border-top:4px solid #1B4332;">
  <h2 class="section-title" style="font-size:1.5rem;">
    SAGE-Tomato: Spatial-Aware Gated Ensemble of CNN and Transformer
    Architectures with Cross-Model Saliency Consensus for Explainable
    Tomato Leaf Disease Classification and Web-Based Deployment
  </h2>
  <p class="section-desc" style="margin-top:8px;">
    MSc Thesis · Department of Computer Science &amp; Engineering ·
    Daffodil International University, Bangladesh ·
    Target: <em>Computers and Electronics in Agriculture</em> (Q1, Elsevier)
  </p>
</div>
""", unsafe_allow_html=True)

# ── ABSTRACT ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-card">
  <h3 class="section-title">Abstract</h3>
  <p style="font-size:0.9rem;color:#475569;line-height:1.8;text-align:justify;">
    Tomato (<em>Solanum lycopersicum</em>) is among the most economically significant
    vegetable crops worldwide, yet highly vulnerable to a diverse range of foliar
    diseases capable of reducing yield by up to 80% if undetected at early stages.
    This thesis proposes <strong>SAGE-Tomato</strong> — a Spatial-Aware Gated Ensemble
    framework that trains four complementary deep architectures independently:
    EfficientNet-B4 (compound scaling), DenseNet-121 (dense skip connections),
    ResNet-50 (residual learning), and Swin-Tiny (shifted-window self-attention).
    Rather than fusing these models through naive soft voting, SAGE-Tomato introduces
    a lightweight <strong>learned gating network</strong> that dynamically weights each
    model's contribution on a per-sample basis, conditioned on the joint softmax outputs.
    The second primary novelty is the <strong>Cross-Model Saliency Consensus Score
    (SCS)</strong> — a quantitative XAI metric derived by computing the spatial
    intersection-over-union of Grad-CAM attention maps generated independently by all
    four models. A high SCS indicates all four architectures spatially agree on which
    leaf region drives the disease prediction, providing a theoretically grounded measure
    of prediction trustworthiness. The complete SAGE-Tomato system achieves
    <strong>99.51% test accuracy</strong> across 10 disease classes on a clean
    10,805-image dataset, and is deployed as an interactive web application with
    Grad-CAM visualization and automated PDF diagnostic reporting.
  </p>
</div>
""", unsafe_allow_html=True)

# ── ARCHITECTURE ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-card">
  <h3 class="section-title">System Architecture</h3>
  <p class="section-desc">
    SAGE-Tomato is a five-phase pipeline from raw image to explainable diagnosis.
  </p>
</div>
""", unsafe_allow_html=True)

arch_cols = st.columns(5)
arch_steps = [
    ("#4C72B0", "1", "EfficientNet-B4", "IMG_SIZE=380\nCompound scaling\nImageNet pretrained\n18.5M params"),
    ("#55A868", "2", "DenseNet-121", "IMG_SIZE=224\nDense connections\nImageNet pretrained\n7.5M params"),
    ("#C44E52", "3", "ResNet-50", "IMG_SIZE=224\nResidual learning\nImageNet pretrained\n24.6M params"),
    ("#8172B2", "4", "Swin-Tiny", "IMG_SIZE=224\nWindow attention\nImageNet pretrained\n27.9M params"),
    ("#1B4332", "5", "SAGE Gate", "40-dim input\nMLP gating network\nPer-sample weights\nFused prediction"),
]
for col, (color, num, name, desc) in zip(arch_cols, arch_steps):
    with col:
        st.markdown(f"""
        <div style="background:{color}11;border:2px solid {color};border-radius:12px;
                    padding:16px 12px;text-align:center;height:160px;">
          <div style="font-family:'Sora',sans-serif;font-size:1.8rem;font-weight:800;
                      color:{color};line-height:1;">{num}</div>
          <div style="font-size:0.8rem;font-weight:700;color:{color};
                      margin:6px 0 8px;">{name}</div>
          <div style="font-size:0.72rem;color:#475569;line-height:1.5;
                      white-space:pre-line;">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

# ── NOVELTIES ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-card">
  <h3 class="section-title">Research Contributions</h3>
  <div class="how-grid">
    <div class="how-step">
      <div class="step-num">C1</div>
      <div class="step-icon">🧠</div>
      <h4>Learned Gate Fusion</h4>
      <p>A lightweight MLP gate learns per-sample, input-conditioned fusion weights
         across 4 architectures — unlike fixed soft voting or entropy-based weighting.</p>
    </div>
    <div class="how-step">
      <div class="step-num">C2</div>
      <div class="step-icon">🗺️</div>
      <h4>Saliency Consensus Score</h4>
      <p>Novel XAI metric: mean pairwise IoU of Grad-CAM binary masks across all 4 models.
         Quantifies spatial agreement as a prediction trust score.</p>
    </div>
    <div class="how-step">
      <div class="step-num">C3</div>
      <div class="step-icon">⚡</div>
      <h4>CNN + Transformer Ensemble</h4>
      <p>First tomato disease paper combining all 4 of EfficientNet-B4, DenseNet-121,
         ResNet-50, and Swin-Tiny in a single learned ensemble.</p>
    </div>
    <div class="how-step">
      <div class="step-num">C4</div>
      <div class="step-icon">📊</div>
      <h4>18-Metric Evaluation</h4>
      <p>Comprehensive evaluation: accuracy, balanced accuracy, macro/weighted F1,
         MCC, Cohen's Kappa, ROC-AUC, Top-2 accuracy, Hamming Loss, Log Loss.</p>
    </div>
    <div class="how-step">
      <div class="step-num">C5</div>
      <div class="step-icon">🌐</div>
      <h4>Web Deployment</h4>
      <p>End-to-end Streamlit app with real-time Grad-CAM, SCS trust score,
         gate weight visualization, and automated PDF diagnostic reports.</p>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── DATASET ───────────────────────────────────────────────────────────────────
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<h3 class="section-title">Dataset — clean_dataset_v3</h3>', unsafe_allow_html=True)

ds_data = [
    ["Total Images", "10,805 (after deduplication from 10,812)"],
    ["Duplicates Removed", "7 near-duplicate images removed"],
    ["Train / Val / Test Split", "Stratified 70 / 15 / 15"],
    ["Train Set", "7,565 images"],
    ["Validation Set", "1,622 images"],
    ["Test Set", "1,618 images"],
    ["Classes", "10 (9 diseases + 1 healthy)"],
    ["Smallest Class", "Tomato mosaic virus (667 / 143 / 143)"],
    ["Largest Class", "Bacterial spot / Yellow Curl (770 / 165 / 165)"],
    ["Imbalance Handling", "Class-weighted CrossEntropyLoss (balanced inverse frequency)"],
    ["Source", "PlantVillage dataset (public benchmark)"],
]
st.markdown('<table class="model-table"><thead><tr><th>Parameter</th><th>Value</th></tr></thead><tbody>'
    + ''.join(f'<tr><td><b>{r[0]}</b></td><td>{r[1]}</td></tr>' for r in ds_data)
    + '</tbody></table>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ── TRAINING DETAILS ──────────────────────────────────────────────────────────
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<h3 class="section-title">Training Configuration</h3>', unsafe_allow_html=True)

tcol1, tcol2 = st.columns(2)
with tcol1:
    st.markdown("""
    <h4 style="color:#1B4332;font-size:0.95rem;margin-bottom:10px;">Backbone Models</h4>
    <table class="model-table">
      <thead><tr><th>Setting</th><th>Value</th></tr></thead>
      <tbody>
        <tr><td>Optimizer</td><td>AdamW</td></tr>
        <tr><td>Head LR</td><td>1e-4</td></tr>
        <tr><td>Backbone LR</td><td>1e-5 (after unfreeze)</td></tr>
        <tr><td>Weight Decay</td><td>1e-4</td></tr>
        <tr><td>Scheduler</td><td>CosineAnnealingLR (eta_min=1e-7)</td></tr>
        <tr><td>Max Epochs</td><td>60</td></tr>
        <tr><td>Early Stopping</td><td>Patience 10 on val Macro-F1</td></tr>
        <tr><td>Unfreeze Strategy</td><td>Gradual (last blocks → full model)</td></tr>
        <tr><td>Grad Clipping</td><td>max_norm=1.0</td></tr>
        <tr><td>Batch Size</td><td>16 (B4) / 32 (others)</td></tr>
      </tbody>
    </table>
    """, unsafe_allow_html=True)

with tcol2:
    st.markdown("""
    <h4 style="color:#1B4332;font-size:0.95rem;margin-bottom:10px;">SAGE Gate</h4>
    <table class="model-table">
      <thead><tr><th>Setting</th><th>Value</th></tr></thead>
      <tbody>
        <tr><td>Gate Input</td><td>40-dim (4 × 10 softmax concat)</td></tr>
        <tr><td>Gate Architecture</td><td>MLP: 40→128→64→4 (softmax)</td></tr>
        <tr><td>Fusion Head</td><td>Linear: 10→64→10</td></tr>
        <tr><td>Normalization</td><td>LayerNorm after each hidden layer</td></tr>
        <tr><td>Dropout</td><td>0.3 (layer 1), 0.2 (layer 2)</td></tr>
        <tr><td>Gate Optimizer</td><td>AdamW, LR=3e-4</td></tr>
        <tr><td>Gate Scheduler</td><td>CosineAnnealingLR</td></tr>
        <tr><td>Gate Epochs</td><td>80 (patience 15)</td></tr>
        <tr><td>Loss</td><td>CrossEntropyLoss + class weights</td></tr>
        <tr><td>Total Gate Params</td><td>~24,900</td></tr>
      </tbody>
    </table>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="app-footer">
  <div class="footer-content">
    <div class="footer-brand">
      <span style="font-size:1.5rem;">🍅</span>
      <span class="footer-title">SAGE-Tomato</span>
    </div>
    <div class="footer-info">
      <span>MSc Thesis · Daffodil International University</span>
      <span class="footer-dot">·</span>
      <span>Akash Al Amin · github.com/akashalamin10</span>
    </div>
    <div class="footer-note">For research purposes only. Always consult an agricultural expert for field diagnosis.</div>
  </div>
</div>
""", unsafe_allow_html=True)
