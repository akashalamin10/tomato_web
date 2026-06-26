"""
SAGE-Tomato Model Inference Module
Handles loading of all 4 backbone models + SAGE Gate
and running real inference on uploaded images.

To use real models:
  1. Upload your .pth checkpoints to Hugging Face Hub
  2. Set HF_REPO_ID in this file
  3. pip install huggingface_hub
  4. Set USING_REAL_MODELS = True
"""

import numpy as np
import torch
import torch.nn as nn
from PIL import Image
import io
import os

USING_REAL_MODELS = True  # Set True when real checkpoints are available

HF_REPO_ID = "akash4529/tomato_sage"  # Update this

NUM_CLASSES = 10

try:
    import timm
    TIMM_AVAILABLE = True
except ImportError:
    TIMM_AVAILABLE = False

DEVICE = torch.device("cpu")  # Use CPU for Streamlit Cloud deployment


# ── Model Definitions (must match training scripts exactly) ───────────────────

class EffNetB4Classifier(nn.Module):
    def __init__(self):
        super().__init__()
        self.backbone = timm.create_model("efficientnet_b4", pretrained=False, num_classes=0)
        self.head = nn.Sequential(
            nn.Dropout(0.4), nn.Linear(self.backbone.num_features, 512),
            nn.GELU(), nn.Dropout(0.3), nn.Linear(512, NUM_CLASSES))
    def forward(self, x): return self.head(self.backbone(x))


class DenseNet121Classifier(nn.Module):
    def __init__(self):
        super().__init__()
        self.backbone = timm.create_model("densenet121", pretrained=False, num_classes=0)
        self.head = nn.Sequential(
            nn.Dropout(0.4), nn.Linear(self.backbone.num_features, 512),
            nn.GELU(), nn.Dropout(0.3), nn.Linear(512, NUM_CLASSES))
    def forward(self, x): return self.head(self.backbone(x))


class ResNet50Classifier(nn.Module):
    def __init__(self):
        super().__init__()
        self.backbone = timm.create_model("resnet50", pretrained=False, num_classes=0)
        self.head = nn.Sequential(
            nn.Dropout(0.4), nn.Linear(self.backbone.num_features, 512),
            nn.GELU(), nn.Dropout(0.3), nn.Linear(512, NUM_CLASSES))
    def forward(self, x): return self.head(self.backbone(x))


class SwinTinyClassifier(nn.Module):
    def __init__(self):
        super().__init__()
        self.backbone = timm.create_model("swin_tiny_patch4_window7_224",
                                          pretrained=False, num_classes=0)
        self.head = nn.Sequential(
            nn.Dropout(0.4), nn.Linear(self.backbone.num_features, 512),
            nn.GELU(), nn.Dropout(0.3), nn.Linear(512, NUM_CLASSES))
    def forward(self, x): return self.head(self.backbone(x))


class SAGEGate(nn.Module):
    def __init__(self, num_models=4, num_classes=10, hidden=128):
        super().__init__()
        self.num_models  = num_models
        self.num_classes = num_classes
        self.gate_mlp = nn.Sequential(
            nn.Linear(num_models * num_classes, hidden),
            nn.LayerNorm(hidden), nn.GELU(), nn.Dropout(0.3),
            nn.Linear(hidden, hidden // 2),
            nn.LayerNorm(hidden // 2), nn.GELU(), nn.Dropout(0.2),
            nn.Linear(hidden // 2, num_models),
        )
        self.fusion_head = nn.Sequential(
            nn.Linear(num_classes, 64), nn.GELU(), nn.Dropout(0.2),
            nn.Linear(64, num_classes),
        )
    def forward(self, x):
        gate_weights = torch.softmax(self.gate_mlp(x), dim=1)
        probs_stack  = x.view(-1, self.num_models, self.num_classes)
        fused_probs  = (probs_stack * gate_weights.unsqueeze(-1)).sum(dim=1)
        out          = self.fusion_head(fused_probs)
        return out, gate_weights, fused_probs


# ── Transforms ────────────────────────────────────────────────────────────────
try:
    from torchvision import transforms
    TRANSFORM_224 = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
    ])
    TRANSFORM_380 = transforms.Compose([
        transforms.Resize((380, 380)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
    ])
except Exception:
    TRANSFORM_224 = None
    TRANSFORM_380 = None


def load_models_from_hf():
    """Download and load all checkpoints from Hugging Face Hub."""
    try:
        from huggingface_hub import hf_hub_download
        ckpts = {}
        for fname in ["best_efficientnetb4.pth", "best_densenet121.pth",
                      "best_resnet50.pth", "best_swintiny.pth",
                      "best_SAGE_Gate_Standard.pth"]:
            path = hf_hub_download(repo_id=HF_REPO_ID, filename=fname)
            ckpts[fname] = path
        return ckpts
    except Exception as e:
        print(f"Could not load from HF Hub: {e}")
        return None


def load_all_models():
    """Load all 5 models. Returns None if not available."""
    if not USING_REAL_MODELS or not TIMM_AVAILABLE:
        return None

    ckpts = load_models_from_hf()
    if not ckpts:
        return None

    try:
        m_b4 = EffNetB4Classifier().to(DEVICE)
        m_b4.load_state_dict(torch.load(ckpts["best_efficientnetb4.pth"],
                                        map_location=DEVICE))
        m_b4.eval()

        m_dn = DenseNet121Classifier().to(DEVICE)
        m_dn.load_state_dict(torch.load(ckpts["best_densenet121.pth"],
                                        map_location=DEVICE))
        m_dn.eval()

        m_rn = ResNet50Classifier().to(DEVICE)
        m_rn.load_state_dict(torch.load(ckpts["best_resnet50.pth"],
                                        map_location=DEVICE))
        m_rn.eval()

        m_sw = SwinTinyClassifier().to(DEVICE)
        m_sw.load_state_dict(torch.load(ckpts["best_swintiny.pth"],
                                        map_location=DEVICE))
        m_sw.eval()

        gate = SAGEGate().to(DEVICE)
        gate.load_state_dict(torch.load(ckpts["best_SAGE_Gate_Standard.pth"],
                                        map_location=DEVICE))
        gate.eval()

        return {"b4": m_b4, "dn": m_dn, "rn": m_rn, "sw": m_sw, "gate": gate}
    except Exception as e:
        print(f"Model loading failed: {e}")
        return None


def run_inference(image_pil, models_dict):
    """
    Run real inference with all 4 models + SAGE gate.
    Returns (pred_idx, individual_probs, gate_weights, final_probs).
    """
    x224 = TRANSFORM_224(image_pil).unsqueeze(0).to(DEVICE)
    x380 = TRANSFORM_380(image_pil).unsqueeze(0).to(DEVICE)

    with torch.no_grad():
        p_b4 = torch.softmax(models_dict["b4"](x380), dim=1)
        p_dn = torch.softmax(models_dict["dn"](x224), dim=1)
        p_rn = torch.softmax(models_dict["rn"](x224), dim=1)
        p_sw = torch.softmax(models_dict["sw"](x224), dim=1)

        gate_input = torch.cat([p_b4, p_dn, p_rn, p_sw], dim=1)
        gate_out, gate_w, _ = models_dict["gate"](gate_input)
        final_probs = torch.softmax(gate_out, dim=1)

    individual = np.array([
        p_b4.cpu().numpy()[0],
        p_dn.cpu().numpy()[0],
        p_rn.cpu().numpy()[0],
        p_sw.cpu().numpy()[0],
    ])
    gate_weights = gate_w.cpu().numpy()[0]
    final        = final_probs.cpu().numpy()[0]
    pred_idx     = int(np.argmax(final))

    return pred_idx, individual, gate_weights, final


def compute_gradcam(image_pil, models_dict, pred_class_idx):
    """
    Compute Grad-CAM maps for all 4 models.
    Returns list of 4 numpy arrays (224x224, normalized 0-1).
    """
    try:
        from pytorch_grad_cam import GradCAM
        from pytorch_grad_cam.utils.model_targets import ClassifierOutputTarget
        import cv2

        x224 = TRANSFORM_224(image_pil).unsqueeze(0).to(DEVICE)
        x380 = TRANSFORM_380(image_pil).unsqueeze(0).to(DEVICE)

        def swin_reshape(tensor):
            if tensor.dim() == 4:
                return tensor.permute(0, 3, 1, 2)
            B, N, C = tensor.shape
            H = W = int(N ** 0.5)
            return tensor.reshape(B, H, W, C).permute(0, 3, 1, 2)

        cams_setup = [
            (models_dict["b4"], [models_dict["b4"].backbone.conv_head],   x380, None),
            (models_dict["dn"], [models_dict["dn"].backbone.features.norm5], x224, None),
            (models_dict["rn"], [models_dict["rn"].backbone.layer4[-1]],  x224, None),
            (models_dict["sw"],
             [models_dict["sw"].backbone.layers[-1].blocks[-1].norm1],
             x224, swin_reshape),
        ]

        targets  = [ClassifierOutputTarget(pred_class_idx)]
        cam_maps = []
        for model, layers, x_inp, reshape in cams_setup:
            gc = GradCAM(model=model, target_layers=layers,
                         reshape_transform=reshape)
            cam = gc(input_tensor=x_inp, targets=targets)[0]
            cam = cam.astype(np.float32)
            cam = cv2.resize(cam, (224, 224))
            if cam.max() > cam.min():
                cam = (cam - cam.min()) / (cam.max() - cam.min())
            cam_maps.append(cam)

        return cam_maps

    except Exception as e:
        print(f"Grad-CAM failed: {e}")
        return None


def compute_scs(cam_maps, thresh_pctile=80):
    """
    Compute Saliency Consensus Score from 4 Grad-CAM maps.
    SCS = mean pairwise IoU of binarized attention masks.
    """
    import numpy as np

    def binarize(m):
        t = np.percentile(m, thresh_pctile)
        return (m >= t).astype(np.uint8)

    def iou(a, b):
        inter = np.logical_and(a, b).sum()
        union = np.logical_or(a, b).sum()
        return inter / union if union > 0 else 0.0

    bins  = [binarize(m) for m in cam_maps]
    pairs = [(bins[i], bins[j])
             for i in range(len(bins))
             for j in range(i + 1, len(bins))]
    return float(np.mean([iou(a, b) for a, b in pairs]))
