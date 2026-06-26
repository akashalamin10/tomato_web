"""SAGE-Tomato — How It Works Page"""
import streamlit as st

st.set_page_config(page_title="How It Works | SAGE-Tomato", page_icon="⚙️", layout="wide", initial_sidebar_state="collapsed")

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
      <p class="app-subtitle">How the System Works — Technical Deep Dive</p>
    </div>
  </div>
  <div class="header-right">
    <div class="stat-chip"><span class="stat-val">5</span><span class="stat-lbl">Phases</span></div>
    <div class="stat-chip"><span class="stat-val">4+1</span><span class="stat-lbl">Models</span></div>
  </div>
</div>
<div class="model-bar">
  <a href="/" style="text-decoration:none;"><span class="model-pill sage">🏠 Home</span></a>
  <a href="/About" style="text-decoration:none;"><span class="model-pill efficientnet">📖 About</span></a>
  <a href="/Results" style="text-decoration:none;"><span class="model-pill densenet">📊 Results</span></a>
  <a href="/Disease_Guide" style="text-decoration:none;"><span class="model-pill resnet">🌿 Disease Guide</span></a>
  <span class="model-pill swin" style="opacity:0.5;">⚙️ How It Works (current)</span>
</div>
""", unsafe_allow_html=True)

# ── Pipeline Overview ──────────────────────────────────────────────────────────
st.markdown("""
<div class="section-card" style="border-top:4px solid #1B4332;">
  <h3 class="section-title">End-to-End Pipeline</h3>
  <p class="section-desc">SAGE-Tomato processes a single leaf image through a 5-stage pipeline in under 2 seconds.</p>
  <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:16px;">
    <div style="background:#EBF5FF;border:1.5px solid #4C72B0;border-radius:10px;padding:12px 18px;text-align:center;flex:1;min-width:120px;">
      <div style="font-size:1.5rem;">📤</div>
      <div style="font-size:0.78rem;font-weight:700;color:#4C72B0;margin-top:4px;">Image Upload</div>
      <div style="font-size:0.7rem;color:#64748B;">JPG/PNG/WEBP</div>
    </div>
    <div style="font-size:1.5rem;color:#94A3B8;">→</div>
    <div style="background:#E8F5E9;border:1.5px solid #55A868;border-radius:10px;padding:12px 18px;text-align:center;flex:1;min-width:120px;">
      <div style="font-size:1.5rem;">🧠</div>
      <div style="font-size:0.78rem;font-weight:700;color:#55A868;margin-top:4px;">4 Backbones</div>
      <div style="font-size:0.7rem;color:#64748B;">Parallel inference</div>
    </div>
    <div style="font-size:1.5rem;color:#94A3B8;">→</div>
    <div style="background:#FFF3E0;border:1.5px solid #E67E22;border-radius:10px;padding:12px 18px;text-align:center;flex:1;min-width:120px;">
      <div style="font-size:1.5rem;">⚖️</div>
      <div style="font-size:0.78rem;font-weight:700;color:#E67E22;margin-top:4px;">SAGE Gate</div>
      <div style="font-size:0.7rem;color:#64748B;">Adaptive weighting</div>
    </div>
    <div style="font-size:1.5rem;color:#94A3B8;">→</div>
    <div style="background:#F3E5F5;border:1.5px solid #8172B2;border-radius:10px;padding:12px 18px;text-align:center;flex:1;min-width:120px;">
      <div style="font-size:1.5rem;">🗺️</div>
      <div style="font-size:0.78rem;font-weight:700;color:#8172B2;margin-top:4px;">Grad-CAM + SCS</div>
      <div style="font-size:0.7rem;color:#64748B;">XAI saliency maps</div>
    </div>
    <div style="font-size:1.5rem;color:#94A3B8;">→</div>
    <div style="background:#F0FAF4;border:1.5px solid #1B4332;border-radius:10px;padding:12px 18px;text-align:center;flex:1;min-width:120px;">
      <div style="font-size:1.5rem;">📄</div>
      <div style="font-size:0.78rem;font-weight:700;color:#1B4332;margin-top:4px;">PDF Report</div>
      <div style="font-size:0.7rem;color:#64748B;">Full diagnosis</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Step 1: Preprocessing ──────────────────────────────────────────────────────
st.markdown("""
<div class="section-card">
  <h3 class="section-title">Step 1 — Image Preprocessing</h3>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;">
    <div>
      <h4 style="color:#1B4332;font-size:0.95rem;margin-bottom:10px;">EfficientNet-B4 (380×380)</h4>
      <div style="font-size:0.85rem;color:#475569;line-height:1.8;">
        • Resize to 380×380 (native B4 resolution)<br>
        • ToTensor() → [0,1] range<br>
        • Normalize: mean=[0.485,0.456,0.406]<br>
        • &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std=[0.229,0.224,0.225]
      </div>
    </div>
    <div>
      <h4 style="color:#1B4332;font-size:0.95rem;margin-bottom:10px;">DenseNet-121, ResNet-50, Swin-Tiny (224×224)</h4>
      <div style="font-size:0.85rem;color:#475569;line-height:1.8;">
        • Resize to 224×224 (native resolution)<br>
        • ToTensor() → [0,1] range<br>
        • Normalize: ImageNet statistics<br>
        • Two separate dataloaders run in sync
      </div>
    </div>
  </div>
  <div style="background:#F8FAFB;border-radius:8px;padding:12px 16px;margin-top:14px;font-size:0.8rem;color:#64748B;">
    💡 <b>Why two resolutions?</b> EfficientNet-B4 was designed for 380×380 via compound scaling. Forcing it to 224 reduces accuracy. All other models use 224 which is their ImageNet pretraining resolution.
  </div>
</div>
""", unsafe_allow_html=True)

# ── Step 2: Backbone Models ────────────────────────────────────────────────────
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<h3 class="section-title">Step 2 — Four Backbone Models</h3>', unsafe_allow_html=True)

models_info = [
    ("#4C72B0","EfficientNet-B4","Compound scaling","conv_head","18.5M",
     "Balances depth, width, and resolution via a compound coefficient. Strong at texture features."),
    ("#55A868","DenseNet-121","Dense connectivity","features.norm5","7.5M",
     "Every layer receives feature maps from all preceding layers. Maximum feature reuse, parameter-efficient."),
    ("#C44E52","ResNet-50","Residual connections","layer4[-1]","24.6M",
     "Skip connections allow gradients to flow through 50 layers. Foundational residual baseline."),
    ("#8172B2","Swin-Tiny","Shifted-window attention","layers[-1].blocks[-1].norm1","27.9M",
     "Hierarchical Transformer with local window attention. Captures global context CNN cannot model."),
]

for color, name, arch, cam_layer, params, desc in models_info:
    st.markdown(f"""
    <div style="border-left:4px solid {color};padding:14px 18px;margin-bottom:12px;
                background:{color}08;border-radius:0 10px 10px 0;">
      <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap;">
        <div style="flex:1;">
          <div style="font-weight:700;color:{color};font-size:1rem;">{name}</div>
          <div style="font-size:0.82rem;color:#64748B;margin:4px 0;">{desc}</div>
        </div>
        <div style="display:flex;gap:16px;flex-shrink:0;flex-wrap:wrap;">
          <div style="text-align:center;">
            <div style="font-size:0.7rem;color:#94A3B8;text-transform:uppercase;">Architecture</div>
            <div style="font-size:0.8rem;font-weight:600;color:#334155;">{arch}</div>
          </div>
          <div style="text-align:center;">
            <div style="font-size:0.7rem;color:#94A3B8;text-transform:uppercase;">Grad-CAM Layer</div>
            <div style="font-size:0.8rem;font-weight:600;color:#334155;">{cam_layer}</div>
          </div>
          <div style="text-align:center;">
            <div style="font-size:0.7rem;color:#94A3B8;text-transform:uppercase;">Parameters</div>
            <div style="font-size:0.8rem;font-weight:600;color:#334155;">{params}</div>
          </div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ── Step 3: SAGE Gate ──────────────────────────────────────────────────────────
st.markdown("""
<div class="section-card" style="border-top:4px solid #1B4332;">
  <h3 class="section-title">Step 3 — SAGE Gate (Primary Novelty)</h3>
  <p class="section-desc">A lightweight MLP that learns how to combine the 4 models' predictions for each specific input image.</p>

  <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:16px;">
    <div>
      <h4 style="color:#1B4332;font-size:0.9rem;margin-bottom:10px;">Gate Architecture</h4>
      <div style="background:#F0FAF4;border:1px solid #A8D5BA;border-radius:10px;padding:14px 16px;font-family:monospace;font-size:0.82rem;line-height:2;">
        Input: [p_B4 ‖ p_DN ‖ p_RN ‖ p_SW] → 40-dim<br>
        Linear(40 → 128) + LayerNorm + GELU + Dropout(0.3)<br>
        Linear(128 → 64) + LayerNorm + GELU + Dropout(0.2)<br>
        Linear(64 → 4) + Softmax → gate weights w<br>
        <br>
        Fused = Σ wᵢ × softmax(backbone_i) → 10-dim<br>
        Linear(10 → 64) + GELU + Dropout(0.2)<br>
        Linear(64 → 10) → final logits
      </div>
    </div>
    <div>
      <h4 style="color:#1B4332;font-size:0.9rem;margin-bottom:10px;">Why This Is Novel</h4>
      <div style="font-size:0.85rem;color:#475569;line-height:1.8;">
        <div style="padding:6px 0;border-bottom:1px solid #F0F4F0;">
          <b style="color:#E74C3C;">❌ Soft voting</b> — fixed 0.25 weight each model, ignores input
        </div>
        <div style="padding:6px 0;border-bottom:1px solid #F0F4F0;">
          <b style="color:#E67E22;">⚠️ Entropy-weighted</b> — scalar weight from entropy, still no learning
        </div>
        <div style="padding:6px 0;">
          <b style="color:#27AE60;">✅ SAGE Gate</b> — non-linear, input-conditioned, end-to-end learned weights per image
        </div>
      </div>
      <div style="background:#FFF9F0;border:1px solid #E67E22;border-radius:8px;padding:10px 14px;margin-top:12px;font-size:0.8rem;color:#475569;">
        📊 Mean confidence weights: B4=0.2504, DN=0.2517, RN=0.2458, SW=0.2521<br>
        Per-sample weights vary dramatically — this is where the gate adds value.
      </div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Step 4: XAI ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-card">
  <h3 class="section-title">Step 4 — Grad-CAM XAI & Saliency Consensus Score</h3>

  <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;">
    <div>
      <h4 style="color:#1B4332;font-size:0.9rem;margin-bottom:10px;">Grad-CAM Process</h4>
      <div style="font-size:0.85rem;color:#475569;line-height:1.8;">
        1. Run backward pass for the predicted class<br>
        2. Compute gradient of class score w.r.t. last conv layer features<br>
        3. Global average pool gradients → importance weights<br>
        4. Weight feature maps → ReLU → normalize to [0,1]<br>
        5. Resize to 224×224 for comparison<br>
        6. Overlay on original image (jet colormap, α=0.5)
      </div>
      <div style="background:#F8FAFB;border-radius:8px;padding:10px 14px;margin-top:10px;font-size:0.8rem;color:#64748B;">
        <b>Swin-Tiny special handling:</b> Output tensor from norm1 is
        (B, H, W, C) → permute to (B, C, H, W) before CAM computation.
        Handles both 3D and 4D tensor shapes for timm version compatibility.
      </div>
    </div>
    <div>
      <h4 style="color:#1B4332;font-size:0.9rem;margin-bottom:10px;">Saliency Consensus Score (SCS)</h4>
      <div style="font-size:0.85rem;color:#475569;line-height:1.8;">
        1. Binarize each CAM at 80th percentile threshold<br>
        2. Compute IoU for all 6 pairs of 4 binary masks<br>
        3. SCS = mean(6 pairwise IoUs)<br>
        4. Range: 0 (complete disagreement) → 1 (perfect agreement)
      </div>
      <div style="display:flex;gap:10px;margin-top:12px;flex-wrap:wrap;">
        <div style="background:#E8F5E9;border:1px solid #27AE60;border-radius:8px;padding:8px 12px;font-size:0.78rem;flex:1;text-align:center;">
          <div style="font-weight:700;color:#27AE60;">SCS ≥ 0.50</div>
          <div style="color:#475569;">High Consensus<br>Reliable prediction</div>
        </div>
        <div style="background:#FFF3E0;border:1px solid #E67E22;border-radius:8px;padding:8px 12px;font-size:0.78rem;flex:1;text-align:center;">
          <div style="font-weight:700;color:#E67E22;">SCS 0.35–0.50</div>
          <div style="color:#475569;">Moderate Consensus<br>Good reliability</div>
        </div>
        <div style="background:#FFEBEE;border:1px solid #E74C3C;border-radius:8px;padding:8px 12px;font-size:0.78rem;flex:1;text-align:center;">
          <div style="font-weight:700;color:#E74C3C;">SCS &lt; 0.35</div>
          <div style="color:#475569;">Low Consensus<br>Verify with expert</div>
        </div>
      </div>
    </div>
  </div>

  <div style="background:#F0FAF4;border:1px solid #A8D5BA;border-radius:10px;padding:14px 18px;margin-top:16px;">
    <b style="color:#1B4332;">📊 Key Research Finding:</b>
    <span style="font-size:0.85rem;color:#475569;"> Pearson r = -0.454 (p&lt;0.0001) between SCS and SAGE gate entropy
    for disease classes (n=270). Classes where models spatially disagree (low SCS) correspond to classes where
    the gate is uncertain (high entropy). Yellow Leaf Curl Virus has the highest SCS (0.513) and lowest gate entropy (0.032)
    — all models look at the same distinctive curled leaf patterns.</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Step 5: PDF ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-card">
  <h3 class="section-title">Step 5 — PDF Diagnostic Report</h3>
  <p class="section-desc">A complete professional report generated using ReportLab, containing all diagnostic information in a printer-ready A4 format.</p>

  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin-top:14px;">
    <div style="background:#F0FAF4;border:1px solid #A8D5BA;border-radius:10px;padding:14px;text-align:center;">
      <div style="font-size:1.5rem;">🎯</div>
      <div style="font-size:0.82rem;font-weight:700;color:#1B4332;margin:6px 0;">Diagnosis Summary</div>
      <div style="font-size:0.75rem;color:#64748B;">Disease, severity, confidence ring, SCS meter</div>
    </div>
    <div style="background:#F0FAF4;border:1px solid #A8D5BA;border-radius:10px;padding:14px;text-align:center;">
      <div style="font-size:1.5rem;">💊</div>
      <div style="font-size:0.82rem;font-weight:700;color:#1B4332;margin:6px 0;">Clinical Recommendations</div>
      <div style="font-size:0.75rem;color:#64748B;">Treatment & prevention side-by-side</div>
    </div>
    <div style="background:#F0FAF4;border:1px solid #A8D5BA;border-radius:10px;padding:14px;text-align:center;">
      <div style="font-size:1.5rem;">🤖</div>
      <div style="font-size:0.82rem;font-weight:700;color:#1B4332;margin:6px 0;">Model Predictions</div>
      <div style="font-size:0.75rem;color:#64748B;">All 4 backbones with confidence & agreement</div>
    </div>
    <div style="background:#F0FAF4;border:1px solid #A8D5BA;border-radius:10px;padding:14px;text-align:center;">
      <div style="font-size:1.5rem;">📊</div>
      <div style="font-size:0.82rem;font-weight:700;color:#1B4332;margin:6px 0;">Probability Table</div>
      <div style="font-size:0.75rem;color:#64748B;">All 10 classes ranked with color bars</div>
    </div>
    <div style="background:#F0FAF4;border:1px solid #A8D5BA;border-radius:10px;padding:14px;text-align:center;">
      <div style="font-size:1.5rem;">⚖️</div>
      <div style="font-size:0.82rem;font-weight:700;color:#1B4332;margin:6px 0;">Gate Weights</div>
      <div style="font-size:0.75rem;color:#64748B;">Per-model trust weights for this image</div>
    </div>
    <div style="background:#F0FAF4;border:1px solid #A8D5BA;border-radius:10px;padding:14px;text-align:center;">
      <div style="font-size:1.5rem;">🗺️</div>
      <div style="font-size:0.82rem;font-weight:700;color:#1B4332;margin:6px 0;">SCS Analysis</div>
      <div style="font-size:0.75francès;color:#64748B;">Spatial consensus meter with interpretation</div>
    </div>
    <div style="background:#F0FAF4;border:1px solid #A8D5BA;border-radius:10px;padding:14px;text-align:center;">
      <div style="font-size:1.5rem;">ℹ️</div>
      <div style="font-size:0.82rem;font-weight:700;color:#1B4332;margin:6px 0;">System Info</div>
      <div style="font-size:0.75rem;color:#64748B;">Full model specs, dataset, timestamp</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="app-footer">
  <div class="footer-content">
    <div class="footer-brand"><span style="font-size:1.5rem;">🍅</span><span class="footer-title">SAGE-Tomato</span></div>
    <div class="footer-info"><span>MSc Thesis · Daffodil International University</span><span class="footer-dot">·</span><span>Akash Al Amin</span></div>
    <div class="footer-note">For research purposes only. Always consult an agricultural expert for field diagnosis.</div>
  </div>
</div>
""", unsafe_allow_html=True)
