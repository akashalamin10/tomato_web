"""
SAGE-Tomato PDF Report Generator
Uses reportlab to build a professional diagnostic PDF report.
"""

import io
import datetime
import numpy as np
from PIL import Image


def build_pdf(image, pred_class, final_probs, individual_probs,
              gate_weights, scs_score, class_names, class_info, model_names):
    """
    Build and return PDF bytes for the SAGE-Tomato diagnostic report.
    """
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.units import mm, cm
        from reportlab.lib.colors import (
            HexColor, white, black, Color
        )
        from reportlab.platypus import (
            SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
            HRFlowable, Image as RLImage, KeepTogether
        )
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
        from reportlab.pdfgen import canvas
        from reportlab.platypus.flowables import Flowable
    except ImportError:
        raise ImportError("reportlab is required: pip install reportlab")

    # ── Colors ────────────────────────────────────────────────────────────────
    GREEN_DARK  = HexColor("#1B4332")
    GREEN_MID   = HexColor("#2D6A4F")
    GREEN_LIGHT = HexColor("#A8D5BA")
    GREEN_BG    = HexColor("#F0FAF4")
    RED         = HexColor("#E74C3C")
    RED_DARK    = HexColor("#C0392B")
    ORANGE      = HexColor("#E67E22")
    PURPLE      = HexColor("#8E44AD")
    GRAY_DARK   = HexColor("#1C1C1E")
    GRAY_MID    = HexColor("#475569")
    GRAY_LIGHT  = HexColor("#94A3B8")
    GRAY_BG     = HexColor("#F8FAFB")
    BORDER      = HexColor("#E8EDE8")
    WHITE       = white

    severity_colors = {
        "None":     HexColor("#27AE60"),
        "Medium":   HexColor("#E67E22"),
        "High":     HexColor("#E74C3C"),
        "Critical": HexColor("#8E44AD"),
    }

    model_colors_hex = ["#4C72B0", "#55A868", "#C44E52", "#8172B2"]
    model_colors = [HexColor(h) for h in model_colors_hex]

    info       = class_info[pred_class]
    confidence = float(final_probs[list(class_names).index(pred_class)
                                   if hasattr(class_names, 'index')
                                   else np.argmax(final_probs)])
    pred_idx   = int(np.argmax(final_probs))
    now        = datetime.datetime.now()

    # ── SCS Label ─────────────────────────────────────────────────────────────
    if scs_score >= 0.50:
        scs_text  = "High Consensus"
        scs_color = HexColor("#27AE60")
        scs_desc  = "All 4 models spatially agree on the disease region."
    elif scs_score >= 0.35:
        scs_text  = "Moderate Consensus"
        scs_color = HexColor("#F39C12")
        scs_desc  = "Models show partial spatial agreement."
    else:
        scs_text  = "Low Consensus"
        scs_color = HexColor("#E74C3C")
        scs_desc  = "Models disagree on the disease region. Consider expert verification."

    # ── Document Setup ─────────────────────────────────────────────────────────
    buf = io.BytesIO()
    W, H = A4
    margin = 18 * mm

    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=margin,
        rightMargin=margin,
        topMargin=10 * mm,
        bottomMargin=15 * mm,
        title="SAGE-Tomato Diagnostic Report",
        author="SAGE-Tomato System",
        subject="Tomato Leaf Disease Diagnosis"
    )

    # ── Styles ────────────────────────────────────────────────────────────────
    styles = getSampleStyleSheet()

    def S(name, **kw):
        return ParagraphStyle(name, **kw)

    H1 = S("H1", fontName="Helvetica-Bold", fontSize=22,
            textColor=WHITE, spaceAfter=2, leading=26)
    H2 = S("H2", fontName="Helvetica-Bold", fontSize=14,
            textColor=GREEN_DARK, spaceAfter=4, leading=18)
    H3 = S("H3", fontName="Helvetica-Bold", fontSize=11,
            textColor=GREEN_DARK, spaceAfter=3, leading=14)
    BODY = S("BODY", fontName="Helvetica", fontSize=9,
             textColor=GRAY_MID, leading=14, spaceAfter=2)
    BODY_DARK = S("BODY_DARK", fontName="Helvetica", fontSize=9,
                  textColor=GRAY_DARK, leading=14)
    SMALL = S("SMALL", fontName="Helvetica", fontSize=8,
              textColor=GRAY_LIGHT, leading=11)
    LABEL = S("LABEL", fontName="Helvetica-Bold", fontSize=8,
              textColor=GRAY_LIGHT, leading=10)
    CENTER = S("CENTER", fontName="Helvetica", fontSize=9,
               textColor=GRAY_MID, alignment=TA_CENTER, leading=12)
    BIG_VAL = S("BIG_VAL", fontName="Helvetica-Bold", fontSize=20,
                textColor=WHITE, alignment=TA_CENTER, leading=24)
    CAPTION = S("CAPTION", fontName="Helvetica-Oblique", fontSize=8,
                textColor=GRAY_LIGHT, alignment=TA_CENTER, leading=10)

    # ── Custom Flowable: Colored Bar ──────────────────────────────────────────
    class ColorBar(Flowable):
        def __init__(self, value, max_val=1.0, color=GREEN_MID,
                     width=None, height=8, label="", label_color=GRAY_DARK):
            super().__init__()
            self.value = value
            self.max_val = max_val
            self.color = color
            self.bar_width = width or (W - 2 * margin - 20)
            self.bar_height = height
            self.label = label
            self.label_color = label_color

        def wrap(self, *args):
            return self.bar_width, self.bar_height + 4

        def draw(self):
            c = self.canv
            bw = self.bar_width
            bh = self.bar_height
            pct = min(self.value / self.max_val, 1.0)
            c.setFillColor(BORDER)
            c.roundRect(0, 0, bw, bh, 4, fill=1, stroke=0)
            if pct > 0:
                c.setFillColor(self.color)
                c.roundRect(0, 0, bw * pct, bh, 4, fill=1, stroke=0)

    class ColoredRect(Flowable):
        def __init__(self, width, height, fill_color,
                     text="", text_color=WHITE, fontsize=10):
            super().__init__()
            self.rect_w = width
            self.rect_h = height
            self.fill_color = fill_color
            self.text = text
            self.text_color = text_color
            self.fontsize = fontsize

        def wrap(self, *args):
            return self.rect_w, self.rect_h

        def draw(self):
            c = self.canv
            c.setFillColor(self.fill_color)
            c.roundRect(0, 0, self.rect_w, self.rect_h, 8, fill=1, stroke=0)
            if self.text:
                c.setFillColor(self.text_color)
                c.setFont("Helvetica-Bold", self.fontsize)
                c.drawCentredString(self.rect_w / 2,
                                    self.rect_h / 2 - self.fontsize * 0.35,
                                    self.text)

    # ── PIL Image to RLImage ───────────────────────────────────────────────────
    def pil_to_rl(pil_img, max_w=None, max_h=None):
        buf2 = io.BytesIO()
        pil_img.save(buf2, format="PNG")
        buf2.seek(0)
        ri = RLImage(buf2)
        if max_w and ri.drawWidth > max_w:
            ratio = max_w / ri.drawWidth
            ri.drawWidth  = max_w
            ri.drawHeight = ri.drawHeight * ratio
        if max_h and ri.drawHeight > max_h:
            ratio = max_h / ri.drawHeight
            ri.drawHeight = max_h
            ri.drawWidth  = ri.drawWidth * ratio
        return ri

    # ── Prepare image thumbnail ───────────────────────────────────────────────
    thumb = image.copy()
    thumb.thumbnail((220, 220), Image.LANCZOS)

    # ── Story ─────────────────────────────────────────────────────────────────
    story = []

    # ── PAGE 1: HEADER BANNER ──────────────────────────────────────────────────
    usable_w = W - 2 * margin

    # Header table: green background with title
    header_data = [[
        Paragraph("🍅  SAGE-Tomato", H1),
        Paragraph("Diagnostic Report", H1)
    ]]
    header_table = Table(header_data, colWidths=[usable_w * 0.55, usable_w * 0.45])
    header_table.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, -1), GREEN_DARK),
        ("TOPPADDING",    (0, 0), (-1, -1), 14),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
        ("LEFTPADDING",   (0, 0), (0, 0),  20),
        ("RIGHTPADDING",  (-1, 0), (-1, 0), 16),
        ("ROUNDEDCORNERS", [8]),
        ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN",         (1, 0), (1, 0),   "RIGHT"),
    ]))
    story.append(header_table)
    story.append(Spacer(1, 4 * mm))

    # Metadata row
    meta_data = [[
        Paragraph(f"<b>Date:</b> {now.strftime('%B %d, %Y')}", BODY_DARK),
        Paragraph(f"<b>Time:</b> {now.strftime('%H:%M:%S')}", BODY_DARK),
        Paragraph(f"<b>Model:</b> SAGE-Gate Standard", BODY_DARK),
        Paragraph(f"<b>Dataset:</b> 10-Class Tomato", BODY_DARK),
    ]]
    meta_t = Table(meta_data, colWidths=[usable_w / 4] * 4)
    meta_t.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, -1), GRAY_BG),
        ("BOX",           (0, 0), (-1, -1), 0.5, BORDER),
        ("TOPPADDING",    (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING",   (0, 0), (-1, -1), 10),
        ("ROUNDEDCORNERS", [6]),
    ]))
    story.append(meta_t)
    story.append(Spacer(1, 6 * mm))

    # ── SECTION 1: DIAGNOSIS SUMMARY ─────────────────────────────────────────
    story.append(Paragraph("1. Diagnosis Summary", H2))
    story.append(HRFlowable(width=usable_w, thickness=1.5,
                            color=GREEN_LIGHT, spaceAfter=4))

    sev_color = severity_colors.get(info["severity"], GRAY_MID)

    diag_left = [
        [Paragraph("DETECTED DISEASE", LABEL)],
        [Paragraph(f'<font size="18"><b>{info["display"]}</b></font>',
                   ParagraphStyle("big", fontName="Helvetica-Bold",
                                  fontSize=18, textColor=sev_color, leading=22))],
        [Spacer(1, 3 * mm)],
        [Paragraph(f"<b>Severity:</b> {info['severity']}", BODY_DARK)],
        [Spacer(1, 2 * mm)],
        [Paragraph(f"<b>Description:</b> {info['description']}", BODY)],
        [Spacer(1, 3 * mm)],
        [Paragraph(f"<b>SAGE Confidence:</b> {confidence * 100:.1f}%", BODY_DARK)],
        [ColorBar(confidence, color=sev_color,
                  width=usable_w * 0.52, height=10)],
        [Spacer(1, 3 * mm)],
        [Paragraph(f"<b>SCS Trust Score:</b> {scs_score:.3f} — {scs_text}", BODY_DARK)],
        [ColorBar(scs_score, color=scs_color,
                  width=usable_w * 0.52, height=10)],
    ]

    diag_left_t = Table(diag_left, colWidths=[usable_w * 0.58])
    diag_left_t.setStyle(TableStyle([
        ("TOPPADDING",    (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("LEFTPADDING",   (0, 0), (-1, -1), 0),
    ]))

    img_rl = pil_to_rl(thumb, max_w=usable_w * 0.36, max_h=60 * mm)

    diag_row = Table(
        [[diag_left_t, img_rl]],
        colWidths=[usable_w * 0.60, usable_w * 0.40]
    )
    diag_row.setStyle(TableStyle([
        ("VALIGN",        (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND",    (0, 0), (-1, -1), GREEN_BG),
        ("BOX",           (0, 0), (-1, -1), 0.5, GREEN_LIGHT),
        ("TOPPADDING",    (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ("LEFTPADDING",   (0, 0), (0, 0),  14),
        ("LEFTPADDING",   (1, 0), (1, 0),  8),
        ("RIGHTPADDING",  (-1, 0), (-1, 0), 14),
        ("ROUNDEDCORNERS", [8]),
    ]))
    story.append(diag_row)
    story.append(Spacer(1, 6 * mm))

    # ── SECTION 2: TREATMENT & PREVENTION ────────────────────────────────────
    story.append(Paragraph("2. Clinical Recommendations", H2))
    story.append(HRFlowable(width=usable_w, thickness=1.5,
                            color=GREEN_LIGHT, spaceAfter=4))

    rec_data = [
        [Paragraph("💊  Recommended Treatment", H3),
         Paragraph("🛡️  Prevention Measures", H3)],
        [Paragraph(info["treatment"], BODY),
         Paragraph(info["prevention"], BODY)],
    ]
    rec_t = Table(rec_data, colWidths=[usable_w / 2 - 4, usable_w / 2 - 4],
                  spaceBefore=2)
    rec_t.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (0, -1), HexColor("#FFF9F9")),
        ("BACKGROUND",    (1, 0), (1, -1), HexColor("#F0FAF4")),
        ("BOX",           (0, 0), (0, -1), 0.5, RED),
        ("BOX",           (1, 0), (1, -1), 0.5, GREEN_LIGHT),
        ("TOPPADDING",    (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("LEFTPADDING",   (0, 0), (-1, -1), 12),
        ("RIGHTPADDING",  (0, 0), (-1, -1), 12),
        ("VALIGN",        (0, 0), (-1, -1), "TOP"),
        ("ROUNDEDCORNERS", [6]),
        ("COLPADDING",    (0, 0), (-1, -1), 4),
    ]))
    story.append(rec_t)
    story.append(Spacer(1, 6 * mm))

    # ── SECTION 3: ENSEMBLE MODEL PREDICTIONS ────────────────────────────────
    story.append(Paragraph("3. Individual Model Predictions", H2))
    story.append(HRFlowable(width=usable_w, thickness=1.5,
                            color=GREEN_LIGHT, spaceAfter=4))

    model_rows = [
        [Paragraph("Model", LABEL),
         Paragraph("Prediction", LABEL),
         Paragraph("Confidence", LABEL),
         Paragraph("Gate Weight", LABEL),
         Paragraph("Agreement", LABEL)]
    ]
    for i, (mname, mcolor) in enumerate(zip(model_names, model_colors)):
        m_pred_idx  = int(np.argmax(individual_probs[i]))
        m_pred_name = class_info[class_names[m_pred_idx]]["display"]
        m_conf      = float(individual_probs[i].max())
        m_weight    = float(gate_weights[i])
        agrees      = "✓ Agrees" if m_pred_idx == pred_idx else "✗ Differs"
        ag_color    = HexColor("#27AE60") if m_pred_idx == pred_idx else RED

        model_rows.append([
            Paragraph(f'<font color="{model_colors_hex[i]}"><b>{mname}</b></font>',
                      BODY_DARK),
            Paragraph(m_pred_name, BODY_DARK),
            Paragraph(f"{m_conf * 100:.1f}%", BODY_DARK),
            Paragraph(f"{m_weight * 100:.1f}%", BODY_DARK),
            Paragraph(f'<font color="{"#27AE60" if m_pred_idx == pred_idx else "#E74C3C"}">'
                      f'<b>{agrees}</b></font>', BODY_DARK),
        ])

    col_w = [usable_w * f for f in [0.26, 0.24, 0.18, 0.16, 0.16]]
    model_t = Table(model_rows, colWidths=col_w)
    model_t.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, 0), GREEN_DARK),
        ("TEXTCOLOR",     (0, 0), (-1, 0), WHITE),
        ("TOPPADDING",    (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING",   (0, 0), (-1, -1), 10),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, GRAY_BG]),
        ("GRID",          (0, 0), (-1, -1), 0.3, BORDER),
        ("ROUNDEDCORNERS", [6]),
    ]))
    story.append(model_t)
    story.append(Spacer(1, 6 * mm))

    # ── SECTION 4: CLASS PROBABILITY TABLE ────────────────────────────────────
    story.append(Paragraph("4. SAGE Gate — Final Class Probabilities", H2))
    story.append(HRFlowable(width=usable_w, thickness=1.5,
                            color=GREEN_LIGHT, spaceAfter=4))

    sorted_idx = np.argsort(final_probs)[::-1]
    prob_rows = [[
        Paragraph("Rank", LABEL),
        Paragraph("Disease Class", LABEL),
        Paragraph("Severity", LABEL),
        Paragraph("Probability", LABEL),
        Paragraph("Bar", LABEL),
    ]]
    for rank, idx in enumerate(sorted_idx, 1):
        cname  = class_names[idx]
        ci     = class_info[cname]
        prob   = float(final_probs[idx])
        sc     = severity_colors.get(ci["severity"], GRAY_MID)
        is_top = (rank == 1)
        prob_rows.append([
            Paragraph(f"<b>#{rank}</b>" if is_top else f"#{rank}", BODY_DARK),
            Paragraph(f'<b>{ci["display"]}</b>' if is_top else ci["display"],
                      ParagraphStyle("pd", fontName="Helvetica-Bold" if is_top
                                    else "Helvetica", fontSize=9,
                                    textColor=sc if is_top else GRAY_DARK,
                                    leading=12)),
            Paragraph(ci["severity"], BODY_DARK),
            Paragraph(f"<b>{prob*100:.1f}%</b>" if is_top else f"{prob*100:.1f}%",
                      BODY_DARK),
            ColorBar(prob, color=sc if is_top else GRAY_LIGHT,
                     width=usable_w * 0.22, height=8),
        ])

    prob_col_w = [usable_w * f for f in [0.08, 0.28, 0.14, 0.12, 0.38]]
    prob_t = Table(prob_rows, colWidths=prob_col_w)
    prob_t.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, 0), GREEN_DARK),
        ("TEXTCOLOR",     (0, 0), (-1, 0), WHITE),
        ("BACKGROUND",    (0, 1), (-1, 1), HexColor("#EBF5FB")),
        ("TOPPADDING",    (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING",   (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 2), (-1, -1), [WHITE, GRAY_BG]),
        ("GRID",          (0, 0), (-1, -1), 0.3, BORDER),
        ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
        ("ROUNDEDCORNERS", [6]),
    ]))
    story.append(prob_t)
    story.append(Spacer(1, 6 * mm))

    # ── SECTION 5: GATE WEIGHTS ────────────────────────────────────────────────
    story.append(Paragraph("5. SAGE Gate Fusion Weights", H2))
    story.append(HRFlowable(width=usable_w, thickness=1.5,
                            color=GREEN_LIGHT, spaceAfter=4))
    story.append(Paragraph(
        "The SAGE gating network dynamically assigns a trust weight to each "
        "backbone model based on their joint softmax outputs for this specific image. "
        "These weights are not fixed — they are computed per-sample, which is the "
        "primary novelty of the SAGE-Tomato system.", BODY))
    story.append(Spacer(1, 4 * mm))

    for i, (mname, mcolor, mhex) in enumerate(
            zip(model_names, model_colors, model_colors_hex)):
        w = float(gate_weights[i])
        gate_row = Table(
            [[Paragraph(f'<font color="{mhex}"><b>{mname}</b></font>', BODY_DARK),
              ColorBar(w, color=mcolor, width=usable_w * 0.58, height=10),
              Paragraph(f"<b>{w*100:.1f}%</b>", BODY_DARK)]],
            colWidths=[usable_w * 0.22, usable_w * 0.62, usable_w * 0.16]
        )
        gate_row.setStyle(TableStyle([
            ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING",    (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LEFTPADDING",   (0, 0), (0, 0),  0),
        ]))
        story.append(gate_row)

    story.append(Spacer(1, 6 * mm))

    # ── SECTION 6: SCS XAI ANALYSIS ──────────────────────────────────────────
    story.append(Paragraph("6. Saliency Consensus Score (XAI Analysis)", H2))
    story.append(HRFlowable(width=usable_w, thickness=1.5,
                            color=GREEN_LIGHT, spaceAfter=4))

    scs_summary = Table([[
        Paragraph(
            f"SCS = <b>{scs_score:.3f}</b> · {scs_text}<br/>"
            f"<font size='8' color='grey'>{scs_desc} The SCS is computed as the "
            f"mean pairwise Intersection-over-Union of Grad-CAM attention masks "
            f"across all 4 backbone models, thresholded at the 80th activation "
            f"percentile. Score range: 0 (complete disagreement) → 1 (perfect "
            f"spatial consensus).</font>",
            BODY_DARK),
    ]])
    scs_summary.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, -1),
         HexColor("#F0FAF4") if scs_score >= 0.35 else HexColor("#FFF5F5")),
        ("BOX",           (0, 0), (-1, -1), 1.5, scs_color),
        ("TOPPADDING",    (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ("LEFTPADDING",   (0, 0), (-1, -1), 14),
        ("RIGHTPADDING",  (0, 0), (-1, -1), 14),
        ("ROUNDEDCORNERS", [8]),
    ]))
    story.append(scs_summary)
    story.append(Spacer(1, 3 * mm))
    story.append(ColorBar(scs_score, color=scs_color, width=usable_w, height=14))
    story.append(Spacer(1, 6 * mm))

    # ── SECTION 7: SYSTEM INFO ────────────────────────────────────────────────
    story.append(Paragraph("7. System Information", H2))
    story.append(HRFlowable(width=usable_w, thickness=1.5,
                            color=GREEN_LIGHT, spaceAfter=4))

    sys_data = [
        ["Parameter",         "Value"],
        ["System Name",       "SAGE-Tomato (Spatial-Aware Gated Ensemble)"],
        ["Architecture",      "EfficientNet-B4 + DenseNet-121 + ResNet-50 + Swin-Tiny"],
        ["Fusion Method",     "Learned MLP Gate (per-sample adaptive weights)"],
        ["XAI Method",        "Grad-CAM + Cross-Model Saliency Consensus (SCS)"],
        ["Test Accuracy",     "99.51% (10-class tomato leaf disease dataset)"],
        ["Total Parameters",  "~78.4M (4 backbones + gate network)"],
        ["Dataset",           "PlantVillage — clean_dataset_v3 (10,805 images, 10 classes)"],
        ["Report Generated",  now.strftime("%Y-%m-%d %H:%M:%S")],
        ["Thesis",            "MSc in CSE — Daffodil International University"],
    ]
    sys_col_w = [usable_w * 0.30, usable_w * 0.70]
    sys_t = Table(
        [[Paragraph(r[0], LABEL if i == 0 else BODY_DARK),
          Paragraph(r[1], LABEL if i == 0 else BODY)]
         for i, r in enumerate(sys_data)],
        colWidths=sys_col_w
    )
    sys_t.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, 0), GREEN_DARK),
        ("TEXTCOLOR",     (0, 0), (-1, 0), WHITE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, GRAY_BG]),
        ("GRID",          (0, 0), (-1, -1), 0.3, BORDER),
        ("TOPPADDING",    (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING",   (0, 0), (-1, -1), 10),
        ("ROUNDEDCORNERS", [6]),
    ]))
    story.append(sys_t)
    story.append(Spacer(1, 8 * mm))

    # ── FOOTER DISCLAIMER ─────────────────────────────────────────────────────
    disclaimer = Table([[
        Paragraph(
            "⚠️  RESEARCH DISCLAIMER: This report is generated by an AI-based "
            "research system developed as part of an MSc thesis. It is intended "
            "for academic and research purposes only. Always consult a qualified "
            "agricultural expert or plant pathologist for definitive field "
            "diagnosis and treatment decisions.", SMALL)
    ]])
    disclaimer.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, -1), HexColor("#FFF9F0")),
        ("BOX",           (0, 0), (-1, -1), 0.5, ORANGE),
        ("TOPPADDING",    (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("LEFTPADDING",   (0, 0), (-1, -1), 12),
        ("RIGHTPADDING",  (0, 0), (-1, -1), 12),
        ("ROUNDEDCORNERS", [6]),
    ]))
    story.append(disclaimer)

    # ── Page numbering callback ────────────────────────────────────────────────
    def add_page_number(canvas_obj, doc_obj):
        canvas_obj.saveState()
        canvas_obj.setFont("Helvetica", 8)
        canvas_obj.setFillColor(GRAY_LIGHT)
        page_num = canvas_obj.getPageNumber()
        canvas_obj.drawCentredString(
            W / 2, 8 * mm,
            f"SAGE-Tomato Diagnostic Report  ·  Page {page_num}  ·  "
            f"Generated {now.strftime('%Y-%m-%d %H:%M')}"
        )
        # Header line on subsequent pages
        if page_num > 1:
            canvas_obj.setFillColor(GREEN_DARK)
            canvas_obj.rect(margin, H - 12 * mm,
                            W - 2 * margin, 2, fill=1, stroke=0)
        canvas_obj.restoreState()

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    buf.seek(0)
    return buf.read()
