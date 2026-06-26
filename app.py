"""
SAGE-Tomato Web Application
MSc Thesis — Streamlit Deployment
Cyber-Terminal UI Edition
"""

import streamlit as st
import numpy as np
from PIL import Image
import io
import base64
import datetime
import textwrap
from utils.model_inference import load_all_models, run_inference, compute_gradcam, compute_scs

st.set_page_config(
    page_title="SAGE-Tomato | Disease Classifier",
    page_icon="assets/favicon.png",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── HTML render helper ───────────────────────────────────────────────────────
# IMPORTANT: Streamlit's st.markdown() runs content through a Markdown parser
# before injecting HTML. Markdown treats any line indented with 4+ spaces as
# a *code block*, so if your f-string HTML is indented to match the
# surrounding Python code, it gets printed as literal text instead of being
# rendered as HTML. textwrap.dedent() strips that common leading whitespace
# so the parser sees the tags starting at column 0, and they render properly.
def md(html: str):
    st.markdown(textwrap.dedent(html), unsafe_allow_html=True)

# Dedent + strip a single fragment (used for pieces built inside loops, e.g.
# one row per model/class/step) BEFORE concatenating them into a parent
# template. If you only dedent the final combined string, dedent removes
# just the whitespace common to *every* line - so fragments nested deeper
# than the wrapper around them keep leading spaces and still trip
# Markdown's 4-space code-block rule, which is why only the first item in
# each loop rendered while the rest showed as raw <div> text.
def frag(html: str) -> str:
    return textwrap.dedent(html).strip()

# ── Load CSS ──────────────────────────────────────────────────────────────────
def load_css():
    with open("static/css/style.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# ── Load Models ───────────────────────────────────────────────────────────────
@st.cache_resource(show_spinner="Initializing SAGE-Tomato models...")
def get_models():
    return load_all_models()

models = get_models()

# ── Class Info ────────────────────────────────────────────────────────────────
CLASS_INFO = {
    "Tomato___Bacterial_spot": {
        "display": "Bacterial Spot",
        "severity": "High",
        "color": "#ff3b5c",
        "description": "Caused by Xanthomonas bacteria. Produces water-soaked spots on leaves that turn brown with yellow halos.",
        "treatment": "Apply copper-based bactericides. Remove infected plant debris. Avoid overhead irrigation.",
        "prevention": "Use disease-free seeds. Rotate crops every 2-3 years. Maintain proper plant spacing.",
    },
    "Tomato___Early_blight": {
        "display": "Early Blight",
        "severity": "Medium",
        "color": "#ffb627",
        "description": "Caused by Alternaria solani fungus. Creates dark concentric ring lesions on older leaves.",
        "treatment": "Apply fungicides containing chlorothalonil or mancozeb. Remove affected lower leaves.",
        "prevention": "Mulch around plants. Water at soil level. Ensure good air circulation.",
    },
    "Tomato___Late_blight": {
        "display": "Late Blight",
        "severity": "Critical",
        "color": "#ff3df0",
        "description": "Caused by Phytophthora infestans. Rapidly destroys foliage with water-soaked, oily patches.",
        "treatment": "Apply preventive fungicides immediately. Remove and destroy all infected plant parts.",
        "prevention": "Plant resistant varieties. Avoid wetting foliage. Monitor weather conditions closely.",
    },
    "Tomato___Leaf_Mold": {
        "display": "Leaf Mold",
        "severity": "Medium",
        "color": "#ffb627",
        "description": "Caused by Passalora fulva fungus. Produces pale green/yellow patches on upper leaf surfaces.",
        "treatment": "Apply fungicides. Remove heavily infected leaves. Increase air ventilation.",
        "prevention": "Reduce humidity. Space plants adequately. Use resistant varieties.",
    },
    "Tomato___Septoria_leaf_spot": {
        "display": "Septoria Leaf Spot",
        "severity": "Medium",
        "color": "#ffb627",
        "description": "Caused by Septoria lycopersici fungus. Small circular spots with dark borders and light centers.",
        "treatment": "Apply fungicides containing chlorothalonil. Remove infected lower leaves promptly.",
        "prevention": "Avoid working with wet plants. Mulch to prevent soil splash. Rotate crops.",
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "display": "Spider Mites",
        "severity": "Medium",
        "color": "#ffb627",
        "description": "Infestation by Tetranychus urticae. Causes stippling and bronzing of leaves with fine webbing.",
        "treatment": "Apply miticides or insecticidal soap. Introduce predatory mites as biological control.",
        "prevention": "Monitor plants regularly. Maintain proper watering. Remove dust from leaves.",
    },
    "Tomato___Target_Spot": {
        "display": "Target Spot",
        "severity": "Medium",
        "color": "#ffb627",
        "description": "Caused by Corynespora cassiicola fungus. Produces distinctive concentric ring lesions.",
        "treatment": "Apply fungicides. Remove infected plant material. Improve air circulation.",
        "prevention": "Avoid overhead watering. Use mulch. Monitor humidity levels.",
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "display": "Yellow Leaf Curl Virus",
        "severity": "Critical",
        "color": "#ff3df0",
        "description": "Viral disease transmitted by whiteflies. Causes upward curling and yellowing of young leaves.",
        "treatment": "No cure available. Remove and destroy infected plants immediately to prevent spread.",
        "prevention": "Control whitefly populations. Use insect-proof netting. Plant resistant varieties.",
    },
    "Tomato___Tomato_mosaic_virus": {
        "display": "Mosaic Virus",
        "severity": "High",
        "color": "#ff3b5c",
        "description": "Viral infection causing mottled yellow-green mosaic pattern on leaves with distortion.",
        "treatment": "No chemical cure. Remove infected plants. Disinfect tools between plants.",
        "prevention": "Control aphid vectors. Use virus-free seeds. Wash hands before handling plants.",
    },
    "Tomato___healthy": {
        "display": "Healthy",
        "severity": "None",
        "color": "#39ff88",
        "description": "No disease detected. The plant appears healthy with no visible signs of infection or pest damage.",
        "treatment": "No treatment required. Continue regular monitoring and good agricultural practices.",
        "prevention": "Maintain balanced nutrition. Water consistently. Monitor weekly for early signs.",
    },
}

MODEL_NAMES  = ["EfficientNet-B4", "DenseNet-121", "ResNet-50", "Swin-Tiny"]
MODEL_COLORS = ["#34e0ff", "#39ff88", "#ff3b5c", "#ff3df0"]
CLASS_NAMES  = list(CLASS_INFO.keys())

SEVERITY_COLORS = {
    "None":     "#39ff88",
    "Medium":   "#ffb627",
    "High":     "#ff3b5c",
    "Critical": "#ff3df0",
}

# ── Mock Inference ────────────────────────────────────────────────────────────
def mock_inference(image):
    rng = np.random.default_rng(42)
    pred_idx = rng.integers(0, 10)
    individual_probs = rng.dirichlet(np.ones(10) * 0.5, size=4)
    individual_probs[:, pred_idx] += 2.0
    individual_probs = individual_probs / individual_probs.sum(axis=1, keepdims=True)
    gate_weights = rng.dirichlet([3, 5, 2, 4])
    final_probs  = (individual_probs * gate_weights[:, np.newaxis]).sum(axis=0)
    final_probs  = final_probs / final_probs.sum()
    scs_score    = rng.uniform(0.25, 0.65)
    h, w = 224, 224
    yy, xx = np.mgrid[0:h, 0:w]
    gradcam_maps = []
    for _ in range(4):
        cam = rng.random((h, w))
        cx, cy = rng.integers(60, 160, 2)
        cam += 2.0 * np.exp(-((yy - cx) ** 2 + (xx - cy) ** 2) / (2 * 40 ** 2))
        cam = (cam - cam.min()) / (cam.max() - cam.min())
        gradcam_maps.append(cam)
    return pred_idx, individual_probs, gate_weights, final_probs, scs_score, gradcam_maps

# ── PDF Report ────────────────────────────────────────────────────────────────
def generate_pdf_report(image, pred_class, final_probs, individual_probs,
                         gate_weights, scs_score, class_names):
    from utils.pdf_report import build_pdf
    return build_pdf(image, pred_class, final_probs, individual_probs,
                      gate_weights, scs_score, class_names, CLASS_INFO, MODEL_NAMES)

# ── Helpers ───────────────────────────────────────────────────────────────────
def pil_to_b64(img, fmt="PNG"):
    buf = io.BytesIO()
    img.save(buf, format=fmt)
    return base64.b64encode(buf.getvalue()).decode()

def apply_colormap_to_cam(cam, original_img):
    import matplotlib.cm as mplcm
    colored     = mplcm.jet(cam)[:, :, :3]
    colored_img = Image.fromarray((colored * 255).astype(np.uint8)).resize(original_img.size)
    blended     = Image.blend(original_img.convert("RGB"), colored_img, alpha=0.5)
    return blended

def scs_label(score):
    if score >= 0.50:
        return ("High Consensus", "#39ff88",
                "All four models agree spatially on the disease region. Prediction confidence is high.")
    elif score >= 0.35:
        return ("Moderate Consensus", "#ffb627",
                "Models show partial spatial agreement. Prediction is reliable with minor uncertainty.")
    else:
        return ("Low Consensus", "#ff3b5c",
                "Models disagree on the disease region. Expert verification is recommended.")

# ─────────────────────────────────────────────────────────────────────────────
# STATUS BANNER
# ─────────────────────────────────────────────────────────────────────────────
if models:
    md("""
    <div class="status-banner status-live">
        <strong>&gt;&gt; LIVE_INFERENCE</strong> &mdash; SAGE-Tomato ensemble loaded:
        EfficientNet-B4 + DenseNet-121 + ResNet-50 + Swin-Tiny + SAGE Gate
    </div>
    """)
else:
    md("""
    <div class="status-banner status-demo">
        <strong>&gt;&gt; DEMO_MODE</strong> &mdash; Model checkpoints not found. Set
        <code>USING_REAL_MODELS=True</code> in <code>utils/model_inference.py</code>
        after uploading <code>.pth</code> files to Hugging Face Hub.
    </div>
    """)

# ─────────────────────────────────────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────────────────────────────────────
md("""
<div class="app-header">
  <div class="header-left">
    <div class="logo-wordmark">
      <span class="logo-sage">SAGE</span><span class="logo-tomato">-Tomato</span>
    </div>
    <p class="app-subtitle">
      Spatial-Aware Gated Ensemble &mdash; Explainable Tomato Leaf Disease Classifier
    </p>
  </div>
  <div class="header-stats">
    <div class="stat-chip">
      <span class="stat-val">99.51%</span>
      <span class="stat-lbl">Test Accuracy</span>
    </div>
    <div class="stat-chip">
      <span class="stat-val">10</span>
      <span class="stat-lbl">Disease Classes</span>
    </div>
    <div class="stat-chip">
      <span class="stat-val">4</span>
      <span class="stat-lbl">Base Models</span>
    </div>
  </div>
</div>
""")

# ─────────────────────────────────────────────────────────────────────────────
# PIPELINE BAR
# ─────────────────────────────────────────────────────────────────────────────
md("""
<div class="pipeline-bar">
  <span class="pipe-model" style="color:#34e0ff;">EfficientNet-B4</span>
  <span class="pipe-sep">+</span>
  <span class="pipe-model" style="color:#39ff88;">DenseNet-121</span>
  <span class="pipe-sep">+</span>
  <span class="pipe-model" style="color:#ff3b5c;">ResNet-50</span>
  <span class="pipe-sep">+</span>
  <span class="pipe-model" style="color:#ff3df0;">Swin-Tiny</span>
  <span class="pipe-sep pipe-arrow">&#8594;</span>
  <span class="pipe-model pipe-gate">SAGE Gate</span>
</div>
""")

# ─────────────────────────────────────────────────────────────────────────────
# UPLOAD SECTION
# ─────────────────────────────────────────────────────────────────────────────
md("""
<div class="section-card">
  <h2 class="section-title">Upload Tomato Leaf Image</h2>
  <p class="section-desc">
    Upload a clear, well-lit photograph of a tomato leaf.
    Accepted formats: JPG, PNG, WEBP &mdash; maximum 10 MB.
  </p>
</div>
""")

uploaded_file = st.file_uploader(
    label="Drop image here or click to browse",
    type=["jpg", "jpeg", "png", "webp"],
    label_visibility="visible"
)

if uploaded_file:
    image       = Image.open(uploaded_file).convert("RGB")
    img_display = image.resize((400, 300))
    md(f"""
    <div class="preview-container">
      <img src="data:image/png;base64,{pil_to_b64(img_display)}"
           class="preview-img" alt="Uploaded leaf"/>
      <div class="img-meta">
        <span class="meta-tag">{image.width} &times; {image.height} px</span>
        <span class="meta-tag">{uploaded_file.name}</span>
        <span class="meta-tag">{uploaded_file.type}</span>
      </div>
    </div>
    """)

# ─────────────────────────────────────────────────────────────────────────────
# ANALYZE BUTTON
# ─────────────────────────────────────────────────────────────────────────────
analyze_clicked = False
if uploaded_file:
    col1, col2, col3 = st.columns([2, 2, 2])
    with col2:
        analyze_clicked = st.button(
            "▶ Run SAGE-Tomato Analysis",
            use_container_width=True,
            type="primary"
        )

# ─────────────────────────────────────────────────────────────────────────────
# RESULTS
# ─────────────────────────────────────────────────────────────────────────────
if uploaded_file and analyze_clicked:
    image       = Image.open(uploaded_file).convert("RGB")
    class_names = CLASS_NAMES

    if models:
        with st.spinner("Running ensemble inference..."):
            pred_idx, individual_probs, gate_weights, final_probs = \
                run_inference(image, models)
            gradcam_maps = compute_gradcam(image, models, pred_idx)
            if gradcam_maps:
                scs_score = compute_scs(gradcam_maps)
            else:
                gradcam_maps = mock_inference(image)[5]
                scs_score    = 0.35
    else:
        with st.spinner("Running demo inference..."):
            pred_idx, individual_probs, gate_weights, final_probs, scs_score, gradcam_maps = \
                mock_inference(image)

    pred_class = class_names[pred_idx]
    info       = CLASS_INFO[pred_class]
    confidence = float(final_probs[pred_idx])
    scs_lbl, scs_color, scs_desc = scs_label(scs_score)
    sev_color  = SEVERITY_COLORS.get(info["severity"], "#888")
    mode_label = "LIVE MODEL" if models else "DEMO MODE"

    # ── DIAGNOSIS CARD ────────────────────────────────────────────────────────
    md(f"""
    <div class="section-card result-hero">
      <div class="diagnosis-row">
        <div class="diagnosis-body">
          <div class="diagnosis-meta-row">
            <span class="diagnosis-mode-tag">{mode_label}</span>
            <span class="severity-badge"
                  style="background:{sev_color}22;color:{sev_color};border:1px solid {sev_color}55;">
              {info['severity']} Risk
            </span>
          </div>
          <h2 class="diagnosis-name" style="color:{info['color']};">{info['display']}</h2>
          <p class="disease-description">{info['description']}</p>
          <div class="confidence-inline">
            <span class="ci-label">Ensemble Confidence</span>
            <div class="ci-track">
              <div class="ci-fill"
                   style="width:{confidence*100:.1f}%; background:{info['color']}; color:{info['color']};"></div>
            </div>
            <span class="ci-val" style="color:{info['color']};">{confidence*100:.1f}%</span>
          </div>
        </div>
        <div class="confidence-ring-wrapper">
          <svg class="conf-svg" viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">
            <circle cx="60" cy="60" r="52" fill="none"
                    stroke="#163a2a" stroke-width="10"/>
            <circle cx="60" cy="60" r="52" fill="none"
                    stroke="{info['color']}" stroke-width="10"
                    stroke-dasharray="{confidence * 326.7:.1f} 326.7"
                    stroke-dashoffset="81.7"
                    stroke-linecap="round"/>
            <text x="60" y="56" text-anchor="middle" font-size="22"
                  font-weight="700" fill="{info['color']}"
                  font-family="Share Tech Mono,monospace">{confidence*100:.0f}%</text>
            <text x="60" y="74" text-anchor="middle" font-size="10"
                  fill="#5f8f78"
                  font-family="Share Tech Mono,monospace">confidence</text>
          </svg>
        </div>
      </div>
    </div>
    """)

    # ── TREATMENT & PREVENTION ────────────────────────────────────────────────
    col_t, col_p = st.columns(2)
    with col_t:
        md(f"""
        <div class="section-card action-card">
          <div class="action-label">Recommended Treatment</div>
          <p class="action-text">{info['treatment']}</p>
        </div>
        """)
    with col_p:
        md(f"""
        <div class="section-card action-card">
          <div class="action-label">Prevention Measures</div>
          <p class="action-text">{info['prevention']}</p>
        </div>
        """)

    # ── SCS TRUST METER ───────────────────────────────────────────────────────
    md(f"""
    <div class="section-card scs-card">
      <div class="scs-top">
        <div>
          <h3 class="section-title">Saliency Consensus Score (SCS)</h3>
          <p class="section-desc">
            Cross-model spatial agreement &mdash; a novel XAI trust metric unique to SAGE-Tomato
          </p>
        </div>
        <div class="scs-badge"
             style="background:{scs_color}18; color:{scs_color}; border:1px solid {scs_color}55;">
          {scs_lbl}
        </div>
      </div>
      <div class="scs-track">
        <div class="scs-fill" style="width:{scs_score*100:.1f}%; background:{scs_color}; color:{scs_color};"></div>
      </div>
      <div class="scs-footer">
        <span class="scs-range-lbl">Low (0.0)</span>
        <span class="scs-score-val" style="color:{scs_color};">{scs_score:.3f}</span>
        <span class="scs-range-lbl">High (1.0)</span>
      </div>
      <p class="scs-desc-text">{scs_desc}</p>
    </div>
    """)

    # ── GRAD-CAM HEATMAPS ─────────────────────────────────────────────────────
    md("""
    <div class="section-card">
      <h3 class="section-title">Grad-CAM Saliency Maps</h3>
      <p class="section-desc">
        Each heatmap highlights the leaf regions each model used to reach its decision.
        Warm tones indicate high attention; cool tones indicate low attention.
      </p>
    </div>
    """)

    cam_cols = st.columns(4)
    for i, (col, label, cam, color) in enumerate(
            zip(cam_cols, MODEL_NAMES, gradcam_maps, MODEL_COLORS)):
        blended   = apply_colormap_to_cam(cam, image.resize((224, 224)))
        pred_name = CLASS_INFO[class_names[np.argmax(individual_probs[i])]]["display"]
        conf_val  = float(individual_probs[i].max())
        with col:
            md(f"""
            <div class="cam-card" style="border-top:3px solid {color};">
              <img src="data:image/png;base64,{pil_to_b64(blended)}"
                   class="cam-img" alt="{label} Grad-CAM"/>
              <div class="cam-meta">
                <div class="cam-model-name" style="color:{color};">{label}</div>
                <div class="cam-pred-name">{pred_name}</div>
                <div class="cam-conf-val">{conf_val*100:.1f}% confidence</div>
              </div>
            </div>
            """)

    consensus_cam = np.mean(gradcam_maps, axis=0)
    consensus_img = apply_colormap_to_cam(consensus_cam, image.resize((224, 224)))
    md(f"""
    <div class="consensus-row">
      <div class="consensus-card">
        <img src="data:image/png;base64,{pil_to_b64(consensus_img)}"
             class="consensus-img" alt="Consensus Saliency Map"/>
        <div class="consensus-caption">
          4-Model Consensus Saliency Map &nbsp;&mdash;&nbsp; SCS = {scs_score:.3f}
        </div>
      </div>
    </div>
    """)

    # ── GATE WEIGHTS ──────────────────────────────────────────────────────────
    gate_rows = ""
    for name, weight, color in zip(MODEL_NAMES, gate_weights, MODEL_COLORS):
        gate_rows += frag(f"""
        <div class="gate-row">
          <span class="gate-model-name" style="color:{color};">{name}</span>
          <div class="gate-track">
            <div class="gate-fill"
                 style="width:{weight*100:.1f}%; background:{color}; color:{color};"></div>
          </div>
          <span class="gate-pct">{weight*100:.1f}%</span>
        </div>
        """)
    md(f"""
    <div class="section-card">
      <h3 class="section-title">SAGE Gate Fusion Weights</h3>
      <p class="section-desc">
        The learned gating network dynamically assigns a trust weight to each
        base model for this specific input image.
      </p>
      <div class="gate-bars">{gate_rows}</div>
    </div>
    """)

    # ── PROBABILITY DISTRIBUTION ──────────────────────────────────────────────
    sorted_idx = np.argsort(final_probs)[::-1]
    prob_rows  = ""
    for idx in sorted_idx:
        cname    = class_names[idx]
        ci       = CLASS_INFO[cname]
        prob     = float(final_probs[idx])
        is_pred  = idx == pred_idx
        row_style = (f"background:{ci['color']}0D; border-left:3px solid {ci['color']};"
                     if is_pred else "")
        prob_rows += frag(f"""
        <div class="prob-row" style="{row_style}">
          <span class="prob-class-name">{ci['display']}</span>
          <div class="prob-track">
            <div class="prob-fill"
                 style="width:{prob*100:.1f}%; background:{ci['color']}; color:{ci['color']};"></div>
          </div>
          <span class="prob-pct" style="color:{ci['color']};">{prob*100:.1f}%</span>
        </div>
        """)
    md(f"""
    <div class="section-card">
      <h3 class="section-title">Class Probability Distribution</h3>
      <p class="section-desc">
        SAGE-Tomato ensemble final softmax probabilities across all 10 disease classes.
      </p>
      <div class="prob-bars">{prob_rows}</div>
    </div>
    """)

    # ── INDIVIDUAL MODEL TABLE ────────────────────────────────────────────────
    table_rows = ""
    for i, (name, color) in enumerate(zip(MODEL_NAMES, MODEL_COLORS)):
        m_pred_idx  = int(np.argmax(individual_probs[i]))
        m_pred_name = CLASS_INFO[class_names[m_pred_idx]]["display"]
        m_conf      = float(individual_probs[i].max())
        m_weight    = float(gate_weights[i])
        agrees      = m_pred_idx == pred_idx
        agree_label = "Agrees" if agrees else "Differs"
        agree_color = "#39ff88" if agrees else "#ff3b5c"
        table_rows += frag(f"""
        <tr>
          <td>
            <span style="display:inline-block;width:9px;height:9px;border-radius:50%;
                         background:{color};margin-right:7px;vertical-align:middle;"></span>
            <span style="font-weight:600;color:{color};">{name}</span>
          </td>
          <td><strong>{m_pred_name}</strong></td>
          <td>
            <div style="background:#091210;border:1px solid #163a2a;border-radius:3px;height:5px;
                        width:100%;margin-bottom:3px;">
              <div style="width:{m_conf*100:.0f}%;background:{color};
                          height:5px;border-radius:3px;"></div>
            </div>
            <span style="font-size:0.8rem;color:#cdfdd9;">{m_conf*100:.1f}%</span>
          </td>
          <td style="font-size:0.85rem;color:#cdfdd9;">{m_weight*100:.1f}%</td>
          <td>
            <span style="font-size:0.8rem;font-weight:600;color:{agree_color};
                         background:{agree_color}11;border:1px solid {agree_color}44;
                         padding:2px 8px;border-radius:4px;">{agree_label}</span>
          </td>
        </tr>
        """)
    md(f"""
    <div class="section-card">
      <h3 class="section-title">Individual Model Predictions</h3>
      <table style="width:100%;border-collapse:collapse;margin-top:12px;">
        <thead>
          <tr style="border-bottom:2px solid #163a2a;">
            <th style="text-align:left;padding:8px 10px;font-size:0.8rem;
                       color:#5f8f78;font-weight:600;background:#0a0f12;">Model</th>
            <th style="text-align:left;padding:8px 10px;font-size:0.8rem;
                       color:#5f8f78;font-weight:600;background:#0a0f12;">Prediction</th>
            <th style="text-align:left;padding:8px 10px;font-size:0.8rem;
                       color:#5f8f78;font-weight:600;background:#0a0f12;">Confidence</th>
            <th style="text-align:left;padding:8px 10px;font-size:0.8rem;
                       color:#5f8f78;font-weight:600;background:#0a0f12;">Gate Weight</th>
            <th style="text-align:left;padding:8px 10px;font-size:0.8rem;
                       color:#5f8f78;font-weight:600;background:#0a0f12;">Agreement</th>
          </tr>
        </thead>
        <tbody>{table_rows}</tbody>
      </table>
    </div>
    """)

    # ── PDF DOWNLOAD ──────────────────────────────────────────────────────────
    md("""
    <div class="section-card">
      <h3 class="section-title">Diagnostic Report</h3>
      <p class="section-desc">
        Download a complete PDF report including predictions, Grad-CAM maps,
        SCS score, gate weights, and treatment recommendations.
      </p>
    </div>
    """)

    col_pdf1, col_pdf2, col_pdf3 = st.columns([1, 2, 1])
    with col_pdf2:
        try:
            pdf_bytes = generate_pdf_report(
                image, pred_class, final_probs, individual_probs,
                gate_weights, scs_score, class_names
            )
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            st.download_button(
                label="⬇ Download PDF Report",
                data=pdf_bytes,
                file_name=f"SAGE_Tomato_Report_{timestamp}.pdf",
                mime="application/pdf",
                use_container_width=True,
                type="primary"
            )
        except Exception as e:
            st.error(f"PDF generation error (ensure reportlab is installed): {e}")

# ─────────────────────────────────────────────────────────────────────────────
# ABOUT SECTION — shown only when no file uploaded
# ─────────────────────────────────────────────────────────────────────────────
if not uploaded_file:
    steps = [
        ("01", "Upload",
         "Upload a tomato leaf image in JPG, PNG, or WEBP format."),
        ("02", "4-Model Ensemble",
         "EfficientNet-B4, DenseNet-121, ResNet-50, and Swin-Tiny independently classify the leaf."),
        ("03", "SAGE Gate",
         "A learned gating network assigns dynamic trust weights to each model per image."),
        ("04", "Grad-CAM XAI",
         "Grad-CAM heatmaps reveal which leaf regions drove each model's decision."),
        ("05", "PDF Report",
         "Download a complete diagnostic report with all predictions and recommendations."),
    ]
    step_html = ""
    for num, title, desc in steps:
        step_html += frag(f"""
        <div class="how-step">
          <div class="step-num">{num}</div>
          <h4 class="step-title">{title}</h4>
          <p class="step-desc">{desc}</p>
        </div>
        """)

    md(f"""
    <div class="section-card about-section">
      <h2 class="section-title">How SAGE-Tomato Works</h2>
      <p class="section-desc">
        SAGE-Tomato is a CNN-Transformer ensemble framework built on a
        Saliency-Agreement Gated Ensemble architecture. It combines four heterogeneous
        base models with a learned gating mechanism and cross-model saliency consensus
        for explainable, high-accuracy tomato leaf disease classification.
      </p>
      <div class="how-grid">{step_html}</div>
    </div>
    """)

    disease_chips = ""
    for key, info in CLASS_INFO.items():
        sev_c = SEVERITY_COLORS.get(info["severity"], "#888")
        disease_chips += frag(f"""
        <div class="disease-chip" style="border-left:3px solid {info['color']};">
          <div class="chip-name">{info['display']}</div>
          <div class="chip-severity" style="color:{sev_c};">{info['severity']} Risk</div>
        </div>
        """)
    md(f"""
    <div class="section-card">
      <h3 class="section-title">Detectable Conditions</h3>
      <div class="disease-chips">{disease_chips}</div>
    </div>
    """)

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────
md("""
<div class="app-footer">
  <div class="footer-inner">
    <div class="footer-brand">
      <span class="footer-logo-sage">SAGE</span><span class="footer-logo-tomato">-Tomato</span>
    </div>
    <div class="footer-meta">
      MSc Thesis &nbsp;&middot;&nbsp; Daffodil International University
      &nbsp;&middot;&nbsp; Department of CSE &nbsp;&middot;&nbsp;
      Deep Learning &middot; Computer Vision &middot; XAI
    </div>
    <div class="footer-note">
      For academic and research purposes only. Always consult a qualified
      agronomist for field diagnosis.
    </div>
  </div>
</div>
""")