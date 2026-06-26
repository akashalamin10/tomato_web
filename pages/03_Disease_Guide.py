"""SAGE-Tomato — Disease Guide Page"""
import streamlit as st

st.set_page_config(page_title="Disease Guide | SAGE-Tomato", page_icon="🌿", layout="wide", initial_sidebar_state="collapsed")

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
      <p class="app-subtitle">Complete Tomato Disease Reference Guide</p>
    </div>
  </div>
  <div class="header-right">
    <div class="stat-chip"><span class="stat-val">10</span><span class="stat-lbl">Conditions</span></div>
    <div class="stat-chip"><span class="stat-val">9</span><span class="stat-lbl">Diseases</span></div>
    <div class="stat-chip"><span class="stat-val">1</span><span class="stat-lbl">Healthy</span></div>
  </div>
</div>
<div class="model-bar">
  <a href="/" style="text-decoration:none;"><span class="model-pill sage">🏠 Home</span></a>
  <a href="/About" style="text-decoration:none;"><span class="model-pill efficientnet">📖 About</span></a>
  <a href="/Results" style="text-decoration:none;"><span class="model-pill densenet">📊 Results</span></a>
  <span class="model-pill resnet" style="opacity:0.5;">🌿 Disease Guide (current)</span>
</div>
""", unsafe_allow_html=True)

DISEASES = [
    {
        "name": "Bacterial Spot",
        "key": "Tomato___Bacterial_spot",
        "icon": "🦠",
        "color": "#E74C3C",
        "severity": "High",
        "pathogen": "Xanthomonas campestris pv. vesicatoria",
        "type": "Bacterial",
        "spread": "Rain splash, contaminated tools, infected seeds",
        "conditions": "Warm (24–30°C), humid weather with rain",
        "symptoms": [
            "Small, water-soaked spots on leaves initially",
            "Spots turn brown/black with yellow halos",
            "Spots may merge to form large necrotic areas",
            "Severe defoliation in advanced stages",
            "Similar spots may appear on stems and fruit",
        ],
        "treatment": [
            "Apply copper-based bactericides (copper hydroxide or copper sulfate)",
            "Use streptomycin-based sprays in early stages",
            "Remove and destroy infected plant debris",
            "Avoid overhead irrigation — use drip systems",
            "Sanitize all gardening tools between plants",
        ],
        "prevention": [
            "Use certified disease-free seeds and transplants",
            "Rotate crops — avoid tomatoes/peppers in same soil for 2–3 years",
            "Maintain proper plant spacing for air circulation",
            "Apply copper fungicides preventively before wet weather",
            "Control weeds that may harbor the bacteria",
        ],
        "economic_impact": "Can reduce yield by 20–50% in severe outbreaks",
        "sage_f1": "0.9910",
        "model_accuracy": "EfficientNet-B4: 97.3% | Best: DenseNet-121 & Swin ~99%",
    },
    {
        "name": "Early Blight",
        "key": "Tomato___Early_blight",
        "icon": "🍂",
        "color": "#E67E22",
        "severity": "Medium",
        "pathogen": "Alternaria solani",
        "type": "Fungal",
        "spread": "Wind-borne spores, rain splash, infected debris",
        "conditions": "Warm (24–29°C), wet/humid conditions",
        "symptoms": [
            "Dark brown spots with concentric rings (target-board pattern)",
            "Yellow halos surrounding the spots",
            "Starts on older, lower leaves first",
            "Severe infection causes leaf drop and defoliation",
            "Stem lesions with dark, sunken areas possible",
        ],
        "treatment": [
            "Apply fungicides: chlorothalonil, mancozeb, or azoxystrobin",
            "Remove affected lower leaves promptly",
            "Spray at 7–10 day intervals during wet weather",
            "Use systemic fungicides for advanced infections",
        ],
        "prevention": [
            "Mulch around plants to prevent soil splash",
            "Water at soil level — avoid wetting foliage",
            "Ensure good air circulation between plants",
            "Remove plant debris at end of season",
            "Apply preventive fungicide sprays during humid periods",
        ],
        "economic_impact": "One of the most common tomato diseases — up to 30% yield loss",
        "sage_f1": "0.9876",
        "model_accuracy": "All models strong; ResNet slightly lower at 93.5%",
    },
    {
        "name": "Late Blight",
        "key": "Tomato___Late_blight",
        "icon": "☠️",
        "color": "#C0392B",
        "severity": "Critical",
        "pathogen": "Phytophthora infestans",
        "type": "Oomycete (water mold)",
        "spread": "Wind-borne spores, rain splash, infected tubers/transplants",
        "conditions": "Cool (10–20°C), wet weather, high humidity",
        "symptoms": [
            "Large, water-soaked, oily-looking patches on leaves",
            "White/grey fuzzy sporulation on undersides of leaves",
            "Rapid browning and death of entire leaves",
            "Dark, greasy-looking lesions on stems",
            "Can destroy entire plants within days",
        ],
        "treatment": [
            "Apply fungicides immediately (metalaxyl, mancozeb, chlorothalonil)",
            "Remove and destroy all infected plant parts",
            "Apply systemic fungicides for systemic infections",
            "Do not compost infected material — burn or bag it",
        ],
        "prevention": [
            "Plant resistant varieties (e.g. Legend, Matt's Wild Cherry)",
            "Avoid overhead watering — use drip irrigation",
            "Monitor weather forecasts — apply fungicides before cool wet spells",
            "Maintain good air circulation",
            "Inspect plants regularly during cool, wet weather",
        ],
        "economic_impact": "Most devastating — caused the Irish Potato Famine; can destroy 100% of crop",
        "sage_f1": "0.9879",
        "model_accuracy": "High agreement across all 4 models — good SCS score (0.44)",
    },
    {
        "name": "Leaf Mold",
        "key": "Tomato___Leaf_Mold",
        "icon": "🍃",
        "color": "#27AE60",
        "severity": "Medium",
        "pathogen": "Passalora fulva (formerly Cladosporium fulvum)",
        "type": "Fungal",
        "spread": "Airborne spores, high humidity environments",
        "conditions": "High humidity (>85%), temperatures 21–24°C",
        "symptoms": [
            "Pale green to yellow patches on upper leaf surfaces",
            "Olive-green to grey-brown velvety growth on undersides",
            "Affected leaves curl upward and dry out",
            "Severe infections cause significant defoliation",
            "Primarily affects greenhouse-grown tomatoes",
        ],
        "treatment": [
            "Apply fungicides (chlorothalonil, mancozeb, copper compounds)",
            "Remove heavily infected leaves",
            "Increase air ventilation in greenhouses",
            "Reduce humidity by improving airflow",
        ],
        "prevention": [
            "Reduce relative humidity below 85%",
            "Space plants adequately — avoid overcrowding",
            "Use resistant varieties where available",
            "Avoid wetting foliage when watering",
            "Ensure good greenhouse ventilation",
        ],
        "economic_impact": "Primarily a greenhouse problem; can cause 15–30% yield loss in enclosed environments",
        "sage_f1": "1.0000",
        "model_accuracy": "Perfect F1 across DenseNet, Swin, and SAGE Gate",
    },
    {
        "name": "Septoria Leaf Spot",
        "key": "Tomato___Septoria_leaf_spot",
        "icon": "🔵",
        "color": "#2980B9",
        "severity": "Medium",
        "pathogen": "Septoria lycopersici",
        "type": "Fungal",
        "spread": "Rain splash, contaminated tools, infected debris",
        "conditions": "Warm (20–25°C), wet, humid conditions",
        "symptoms": [
            "Numerous small circular spots with dark brown borders",
            "Centers of spots are tan to grey with dark specks (pycnidia)",
            "Spots are 3–5mm diameter with distinct margins",
            "Starts on lower/older leaves and moves upward",
            "Severe infections cause complete defoliation from bottom up",
        ],
        "treatment": [
            "Apply fungicides: chlorothalonil, mancozeb, copper compounds",
            "Begin treatment at first sign of infection",
            "Remove infected lower leaves promptly",
            "Spray at 7–10 day intervals during wet periods",
        ],
        "prevention": [
            "Avoid working with wet plants (spreads spores)",
            "Mulch to prevent soil splash onto lower leaves",
            "Rotate crops — do not plant tomatoes in same spot for 2+ years",
            "Remove all plant debris at end of season",
            "Water at the base of plants",
        ],
        "economic_impact": "Very common disease — significant defoliation weakens plants and reduces fruit quality",
        "sage_f1": "1.0000",
        "model_accuracy": "Perfect F1 on SAGE Gate despite being highest entropy class (0.486)",
    },
    {
        "name": "Spider Mites (Two-Spotted)",
        "key": "Tomato___Spider_mites Two-spotted_spider_mite",
        "icon": "🕷️",
        "color": "#E67E22",
        "severity": "Medium",
        "pathogen": "Tetranychus urticae (arthropod pest)",
        "type": "Pest (Arachnid)",
        "spread": "Wind dispersal, infested transplants, physical contact",
        "conditions": "Hot (>30°C), dry conditions; drought stress",
        "symptoms": [
            "Fine stippling (tiny yellow/white dots) on upper leaf surface",
            "Bronze or reddish discoloration of leaves",
            "Fine webbing visible on undersides of leaves and between stems",
            "Leaves become dry, curl and drop in severe infestations",
            "Tiny moving dots visible under magnification on leaf undersides",
        ],
        "treatment": [
            "Apply miticides (abamectin, bifenazate, hexythiazox)",
            "Use insecticidal soap or neem oil for mild infestations",
            "Introduce predatory mites (Phytoseiulus persimilis)",
            "Strong water jets to dislodge mites from leaves",
            "Rotate miticide classes to prevent resistance",
        ],
        "prevention": [
            "Monitor plants regularly — check leaf undersides with magnifying glass",
            "Maintain proper irrigation — drought stress worsens infestations",
            "Remove dusty conditions that reduce predator activity",
            "Use reflective mulch to deter mites",
            "Avoid broad-spectrum insecticides that kill natural predators",
        ],
        "economic_impact": "Can cause 30–60% yield loss; also attacks fruit causing russeting",
        "sage_f1": "0.9970",
        "model_accuracy": "Strong across all models; lowest gate entropy (0.107) indicating high confidence",
    },
    {
        "name": "Target Spot",
        "key": "Tomato___Target_Spot",
        "icon": "🎯",
        "color": "#8E44AD",
        "severity": "Medium",
        "pathogen": "Corynespora cassiicola",
        "type": "Fungal",
        "spread": "Airborne spores, rain splash, infected plant debris",
        "conditions": "Warm (25–30°C), high humidity",
        "symptoms": [
            "Brown lesions with distinctive concentric rings (target pattern)",
            "Lesions surrounded by yellow halos",
            "Spots range from 1cm to several cm in diameter",
            "Can appear on leaves, stems, and fruit",
            "Advanced infections cause significant defoliation",
        ],
        "treatment": [
            "Apply fungicides: azoxystrobin, chlorothalonil, or mancozeb",
            "Remove infected plant material",
            "Improve air circulation around plants",
            "Apply preventive sprays during warm, humid weather",
        ],
        "prevention": [
            "Avoid overhead irrigation",
            "Use mulch to prevent soil splash",
            "Monitor humidity levels",
            "Maintain proper plant spacing",
            "Remove crop debris thoroughly at season end",
        ],
        "economic_impact": "Increasingly common — can cause 20–40% yield loss in warm, humid regions",
        "sage_f1": "1.0000",
        "model_accuracy": "Perfect F1 on SAGE Gate test set",
    },
    {
        "name": "Yellow Leaf Curl Virus",
        "key": "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
        "icon": "🦟",
        "color": "#F39C12",
        "severity": "Critical",
        "pathogen": "Tomato Yellow Leaf Curl Virus (TYLCV) — Begomovirus",
        "type": "Viral (transmitted by whitefly Bemisia tabaci)",
        "spread": "Whitefly (Bemisia tabaci) — persistent, circulative transmission",
        "conditions": "Any condition where whitefly populations thrive (warm, dry)",
        "symptoms": [
            "Upward curling and cupping of young leaves",
            "Yellowing (chlorosis) of leaf margins and interveinal areas",
            "Stunted plant growth and reduced leaf size",
            "Flower drop leading to poor fruit set",
            "Plants infected early produce little or no fruit",
        ],
        "treatment": [
            "No cure for infected plants — remove and destroy immediately",
            "Control whitefly vectors with imidacloprid, thiamethoxam",
            "Use yellow sticky traps to monitor whitefly populations",
            "Apply insecticidal soap or neem oil for whitefly control",
        ],
        "prevention": [
            "Plant resistant/tolerant varieties (TY-1, TY-3 resistance genes)",
            "Use insect-proof netting to exclude whiteflies",
            "Apply reflective mulch to deter whiteflies",
            "Plant in areas with good air movement",
            "Control weeds that harbor TYLCV and whiteflies",
        ],
        "economic_impact": "Can cause 100% crop loss if infection occurs early in season",
        "sage_f1": "0.9877",
        "model_accuracy": "Highest SCS (0.513) — all models agree spatially on characteristic leaf curl",
    },
    {
        "name": "Mosaic Virus",
        "key": "Tomato___Tomato_mosaic_virus",
        "icon": "🧬",
        "color": "#16A085",
        "severity": "High",
        "pathogen": "Tomato Mosaic Virus (ToMV) — Tobamovirus",
        "type": "Viral (mechanically transmitted)",
        "spread": "Contact transmission — hands, tools, contaminated soil, seeds",
        "conditions": "Spreads easily through mechanical contact; no vector needed",
        "symptoms": [
            "Mottled yellow-green mosaic pattern on leaves",
            "Leaf distortion, curling, and blistering",
            "Stunted plant growth",
            "Fruit may show internal browning or necrosis",
            "Symptoms vary — may be confused with nutritional deficiencies",
        ],
        "treatment": [
            "No chemical cure — remove and destroy infected plants",
            "Disinfect tools with 10% bleach solution between plants",
            "Wash hands thoroughly before handling plants",
            "Remove and bag infected plant material — do not compost",
        ],
        "prevention": [
            "Use virus-free, certified seeds from reliable sources",
            "Wash hands before and after handling plants",
            "Disinfect tools, stakes, and equipment regularly",
            "Control aphid populations (vector for some strains)",
            "Plant resistant varieties where available",
        ],
        "economic_impact": "Highly persistent in soil and on tools; can cause 10–25% yield reduction",
        "sage_f1": "1.0000",
        "model_accuracy": "Perfect F1 across all models including EfficientNet-B4",
    },
    {
        "name": "Healthy",
        "key": "Tomato___healthy",
        "icon": "✅",
        "color": "#27AE60",
        "severity": "None",
        "pathogen": "N/A — No disease detected",
        "type": "N/A",
        "spread": "N/A",
        "conditions": "Optimal growing conditions",
        "symptoms": [
            "Vibrant, uniform green leaf coloration",
            "No spots, lesions, or discoloration",
            "Leaves are flat and not distorted or curled",
            "No webbing, frass, or signs of pest activity",
            "Strong, upright stem with normal leaf size",
        ],
        "treatment": [
            "No treatment required",
            "Continue regular monitoring schedule",
            "Maintain balanced fertilization (N-P-K)",
            "Ensure consistent watering schedule",
        ],
        "prevention": [
            "Monitor plants weekly for early signs of disease",
            "Maintain balanced nutrition — avoid over-fertilization",
            "Water consistently and at root level",
            "Practice crop rotation annually",
            "Remove weeds regularly to reduce pest/disease pressure",
        ],
        "economic_impact": "Healthy plants — maximum yield potential",
        "sage_f1": "1.0000",
        "model_accuracy": "Perfect F1; gate almost exclusively trusts DenseNet-121 (99.6% weight)",
    },
]

# ── Search/Filter ──────────────────────────────────────────────────────────────
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<h3 class="section-title">🌿 Tomato Disease & Condition Reference</h3>', unsafe_allow_html=True)
st.markdown('<p class="section-desc">Complete clinical reference for all 10 tomato leaf conditions detectable by SAGE-Tomato. Click any disease card to expand full details.</p>', unsafe_allow_html=True)

sev_filter = st.selectbox("Filter by Severity", ["All", "Critical", "High", "Medium", "None"])
filtered = DISEASES if sev_filter == "All" else [d for d in DISEASES if d["severity"] == sev_filter]
st.markdown(f'<p style="font-size:0.8rem;color:#64748B;">Showing {len(filtered)} of {len(DISEASES)} conditions</p>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── Disease Cards ──────────────────────────────────────────────────────────────
sev_colors = {"None": "#27AE60", "Medium": "#E67E22", "High": "#E74C3C", "Critical": "#8E44AD"}

for disease in filtered:
    color = disease["color"]
    sev_c = sev_colors.get(disease["severity"], "#888")
    with st.expander(f"{disease['icon']}  {disease['name']}  ·  {disease['severity']} Risk  ·  SAGE F1: {disease['sage_f1']}"):

        st.markdown(f"""
        <div style="background:{color}0D;border-left:4px solid {color};
                    border-radius:0 10px 10px 0;padding:14px 18px;margin-bottom:16px;">
          <div style="display:flex;gap:24px;flex-wrap:wrap;">
            <div><span style="font-size:0.72rem;color:#64748B;text-transform:uppercase;letter-spacing:0.5px;">Pathogen</span>
              <div style="font-weight:600;color:#1C1C1E;font-size:0.875rem;">{disease['pathogen']}</div></div>
            <div><span style="font-size:0.72rem;color:#64748B;text-transform:uppercase;letter-spacing:0.5px;">Type</span>
              <div style="font-weight:600;color:#1C1C1E;font-size:0.875rem;">{disease['type']}</div></div>
            <div><span style="font-size:0.72rem;color:#64748B;text-transform:uppercase;letter-spacing:0.5px;">Spread</span>
              <div style="font-weight:600;color:#1C1C1E;font-size:0.875rem;">{disease['spread']}</div></div>
            <div><span style="font-size:0.72rem;color:#64748B;text-transform:uppercase;letter-spacing:0.5px;">Favourable Conditions</span>
              <div style="font-weight:600;color:#1C1C1E;font-size:0.875rem;">{disease['conditions']}</div></div>
          </div>
          <div style="margin-top:10px;">
            <span style="font-size:0.72rem;color:#64748B;text-transform:uppercase;letter-spacing:0.5px;">Economic Impact</span>
            <div style="font-weight:600;color:{sev_c};font-size:0.875rem;">{disease['economic_impact']}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f'<div style="font-weight:700;color:#1B4332;margin-bottom:8px;font-size:0.9rem;">🔍 Symptoms</div>', unsafe_allow_html=True)
            for s in disease["symptoms"]:
                st.markdown(f'<div style="font-size:0.82rem;color:#475569;padding:4px 0;border-bottom:1px solid #F0F4F0;">• {s}</div>', unsafe_allow_html=True)

        with col2:
            st.markdown(f'<div style="font-weight:700;color:#E74C3C;margin-bottom:8px;font-size:0.9rem;">💊 Treatment</div>', unsafe_allow_html=True)
            for t in disease["treatment"]:
                st.markdown(f'<div style="font-size:0.82rem;color:#475569;padding:4px 0;border-bottom:1px solid #F0F4F0;">• {t}</div>', unsafe_allow_html=True)

        with col3:
            st.markdown(f'<div style="font-weight:700;color:#1B4332;margin-bottom:8px;font-size:0.9rem;">🛡️ Prevention</div>', unsafe_allow_html=True)
            for p in disease["prevention"]:
                st.markdown(f'<div style="font-size:0.82rem;color:#475569;padding:4px 0;border-bottom:1px solid #F0F4F0;">• {p}</div>', unsafe_allow_html=True)

        st.markdown(f"""
        <div style="background:#F8FAFB;border:1px solid #E8EDE8;border-radius:8px;
                    padding:10px 14px;margin-top:12px;font-size:0.8rem;color:#64748B;">
          🤖 <b>SAGE-Tomato performance:</b> F1={disease['sage_f1']} · {disease['model_accuracy']}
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
