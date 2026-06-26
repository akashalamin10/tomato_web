# SAGE-Tomato Web Application

**Spatial-Aware Gated Ensemble for Tomato Leaf Disease Classification**
MSc Thesis — Daffodil International University

---

## Project Structure

```
sage_tomato_app/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── .streamlit/
│   └── config.toml                 # Streamlit theme & server config
├── static/
│   └── css/
│       └── style.css               # Full design system stylesheet
└── utils/
    ├── __init__.py
    ├── pdf_report.py               # PDF diagnostic report generator
    └── model_inference.py          # Model loading & inference module
```

---

## Local Development

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

App opens at: http://localhost:8501

---

## Connecting Real Models

### Step 1 — Upload checkpoints to Hugging Face Hub

```bash
pip install huggingface_hub
huggingface-cli login

# Upload each .pth file from Kaggle
huggingface-cli upload YOUR_USERNAME/sage-tomato-models \
    best_efficientnetb4.pth
huggingface-cli upload YOUR_USERNAME/sage-tomato-models \
    best_densenet121.pth
huggingface-cli upload YOUR_USERNAME/sage-tomato-models \
    best_resnet50.pth
huggingface-cli upload YOUR_USERNAME/sage-tomato-models \
    best_swintiny.pth
huggingface-cli upload YOUR_USERNAME/sage-tomato-models \
    best_SAGE_Gate_Standard.pth
```

### Step 2 — Update model_inference.py

```python
# In utils/model_inference.py, change:
USING_REAL_MODELS = True
HF_REPO_ID = "YOUR_USERNAME/sage-tomato-models"
```

### Step 3 — Update app.py inference call

Replace the `mock_inference(image)` call in `app.py` with:

```python
# At top of app.py, add:
import streamlit as st
from utils.model_inference import load_all_models, run_inference, compute_gradcam, compute_scs

@st.cache_resource
def get_models():
    return load_all_models()

# In the analysis block, replace mock_inference with:
models = get_models()
if models:
    pred_idx, individual_probs, gate_weights, final_probs = \
        run_inference(image, models)
    gradcam_maps = compute_gradcam(image, models, pred_idx) or []
    scs_score = compute_scs(gradcam_maps) if gradcam_maps else 0.35
else:
    # Fall back to mock
    pred_idx, individual_probs, gate_weights, final_probs, scs_score, gradcam_maps = \
        mock_inference(image)
```

---

## Streamlit Cloud Deployment

1. Push this project to a GitHub repository
2. Go to https://share.streamlit.io
3. Connect your GitHub repo
4. Set main file: `app.py`
5. Add secrets if needed (HF_TOKEN for private HF repos)

### Secrets (if HF repo is private)

In Streamlit Cloud dashboard → Secrets:
```toml
HF_TOKEN = "hf_your_token_here"
```

---

## Features

| Feature | Status |
|---|---|
| 10-class tomato disease classification | ✅ |
| SAGE gated ensemble (4 models) | ✅ |
| Grad-CAM XAI heatmaps | ✅ |
| Saliency Consensus Score (SCS) | ✅ |
| PDF diagnostic report | ✅ |
| Gate weight visualization | ✅ |
| Class probability distribution | ✅ |
| Treatment & prevention recommendations | ✅ |
| Responsive design | ✅ |
| Mobile-friendly | ✅ |

---

## Performance

| Model | Accuracy | Macro F1 | MCC |
|---|---|---|---|
| EfficientNet-B4 | 98.70% | 98.72% | 0.9856 |
| DenseNet-121 | 99.51% | 99.51% | 0.9945 |
| ResNet-50 | 97.22% | 97.25% | 0.9691 |
| Swin-Tiny | 99.51% | 99.51% | 0.9945 |
| **SAGE Gate (this work)** | **99.51%** | **99.51%** | **0.9945** |

---

## Citation

If you use SAGE-Tomato in your research, please cite:

```
@mastersthesis{sage_tomato_2025,
  title  = {SAGE-Tomato: Spatial-Aware Gated Ensemble of CNN and
             Transformer Architectures with Cross-Model Saliency Consensus
             for Explainable Tomato Leaf Disease Classification},
  author = {Akash Al Amin},
  school = {Daffodil International University},
  year   = {2025}
}
```

---

## Contact

- GitHub: github.com/akashalamin10
- Portfolio: akashalamin10.github.io/My_Portfolio
