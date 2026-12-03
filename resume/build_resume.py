"""Builds an ATS-friendly resume as DOCX and HTML (the HTML is printed to PDF).

Edit CONTACT and the sections below, then run:
    python build_resume.py
Needs: pip install python-docx
"""
import html
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, Inches, RGBColor

OUT = Path(__file__).parent
NAME = "Tuba Younas"
TITLE = "AI/ML Engineer | Machine Learning & Deep Learning"

CONTACT = {
    "email": "",      # add your email, e.g. name@gmail.com
    "phone": "",      # add your phone, e.g. +92 300 0000000
    "location": "Rahim Yar Khan, Pakistan",
    "linkedin": "",   # e.g. linkedin.com/in/your-name
    "github": "github.com/itubayounas",
    "portfolio": "",  # add your Vercel link after deploying
}

SUMMARY = (
    "AI/ML engineer and BS Computer Science student who builds and deploys end-to-end machine "
    "learning applications, with a completed AI & ML internship at Innoverse. Experienced in deep learning for computer vision (TensorFlow, Keras, "
    "CNNs, transfer learning), classical ML with scikit-learn, explainable AI with SHAP, and "
    "shipping models as live Streamlit and full-stack web apps. Reached about 91% test accuracy "
    "on EuroSAT satellite imagery and 0.81 ROC AUC with 0.77 recall on employee attrition prediction."
)

SKILLS = [
    ("Machine Learning", "Supervised learning, Classification, Logistic Regression, Random Forest, "
     "K-Means, Agglomerative Clustering, DBSCAN, Class imbalance handling, Model evaluation "
     "(Accuracy, Precision, Recall, F1, ROC AUC, Silhouette score)"),
    ("Deep Learning & Computer Vision", "TensorFlow, Keras, Convolutional Neural Networks (CNN), "
     "Transfer learning, Fine-tuning, MobileNetV2, Image preprocessing, Data augmentation"),
    ("Explainable & Applied AI", "SHAP, Feature importance, LLM API integration, Prompt design"),
    ("Data Science", "Python, Pandas, NumPy, scikit-learn, Feature engineering, One-hot and label "
     "encoding, Feature scaling, Matplotlib, Seaborn, Jupyter Notebook, Google Colab"),
    ("Deployment & Tools", "Streamlit, Streamlit Community Cloud, Model serialization (joblib, Keras), "
     "REST APIs, Git, GitHub, Virtual environments"),
    ("Software Engineering", "JavaScript, React, Node.js, Express, MongoDB (MERN), React Native, "
     "Flutter, Firebase, Tailwind CSS"),
]

EXPERIENCE = [
    {
        "role": "Artificial Intelligence & Machine Learning Intern",
        "org": "Innoverse",
        "dates": "Aug 2025 - Sep 2025 (6 weeks)",
        "bullets": [
            "Completed a 6-week AI and machine learning internship focused on real-world ML applications.",
            "Applied data preprocessing, model training and evaluation techniques to practical problems, "
            "recognised for strong analytical, technical and problem-solving skills.",
        ],
    },
]

PROJECTS = [
    {
        "name": "EuroSAT Land Cover Classifier",
        "stack": "Python, TensorFlow, Keras, MobileNetV2, NumPy, Streamlit",
        "links": "eurosat-classifier-1799.streamlit.app | github.com/itubayounas/EuroSAT-Classifier",
        "bullets": [
            "Built a deep learning model that classifies Sentinel-2 satellite images into 10 land-cover "
            "classes using the 27,000-image EuroSAT dataset.",
            "Improved test accuracy from 85% with a custom CNN baseline to about 91% using transfer "
            "learning and fine-tuning of MobileNetV2.",
            "Embedded preprocessing (rescaling) in the Keras model to keep training and inference consistent.",
            "Deployed a Streamlit web app showing the predicted class, confidence, top-3 predictions and "
            "per-class probabilities.",
        ],
    },
    {
        "name": "Employee Attrition Prediction System",
        "stack": "Python, scikit-learn, SHAP, Pandas, Matplotlib, Streamlit",
        "links": "employee-attrition-prediction-system1799.streamlit.app | github.com/itubayounas/Employee_Attrition_Prediction",
        "bullets": [
            "Developed a class-balanced Logistic Regression model on the IBM HR dataset (1,470 employees, "
            "34 features) to predict employee attrition.",
            "Prioritized recall for the minority class, achieving 0.77 recall, 0.81 ROC AUC and 75.2% "
            "accuracy on a 20% holdout set.",
            "Integrated SHAP explanations (bar and waterfall plots) to show the top factors behind each prediction.",
            "Converted top risk drivers into targeted HR retention recommendations with a downloadable report.",
        ],
    },
    {
        "name": "AcadCare: Student Stress Predictor",
        "stack": "Python, scikit-learn, Pandas, React, Node.js, Express, Tailwind CSS",
        "links": "github.com/itubayounas/Student_Stress_Predictor",
        "bullets": [
            "Built a machine learning web app that predicts student academic stress as low, medium or high "
            "from survey responses.",
            "Preprocessed survey data with one-hot encoding and moved from Logistic Regression to a "
            "Random Forest classifier with a saved preprocessing pipeline.",
            "Integrated the Python model with a React front end through a Node.js/Express REST API returning JSON.",
        ],
    },
    {
        "name": "StudyAI: AI-Powered Study Assistant",
        "stack": "LLM API, React Native, Expo, Firebase",
        "links": "github.com/itubayounas/StudyNova",
        "bullets": [
            "Integrated a large language model API to generate quizzes, flashcards and chat answers from "
            "uploaded PDF and DOCX study material.",
            "Implemented SM-2 spaced repetition for flashcard revision and stored user data in Firebase Firestore.",
        ],
    },
    {
        "name": "Iris Clustering Analysis",
        "stack": "Python, scikit-learn, Pandas, Seaborn",
        "links": "github.com/itubayounas/Iris-Clustering-Project",
        "bullets": [
            "Compared K-Means, Agglomerative Clustering and DBSCAN on standardized features; K-Means scored "
            "best with a silhouette score of 0.55.",
        ],
    },
]

OTHER = [
    "MedVise: MERN healthcare platform for doctor-patient appointments with secure login and admin verification.",
    "NexusCore: MERN inventory management app with real-time stock tracking and an analytics dashboard.",
    "MessEase: Mess management mobile app built with Flutter and Firebase.",
]

EDUCATION = {
    "degree": "Bachelor of Science in Computer Science",
    "school": "Khawaja Fareed University of Engineering and Information Technology (KFUEIT), Rahim Yar Khan",
    "dates": "",  # e.g. "2022 - 2026"
}

TRAINING = [
    "AI & Machine Learning Internship Certificate, Innoverse (Sep 2025)",
    "Artificial Intelligence & Machine Learning Course (4 weeks), Skillify (Sep 2025)",
    "MERN Stack Development Program (Cohort 9): Node.js and React.js",
]


def contact_line():
    keys = ["email", "phone", "location", "linkedin", "github", "portfolio"]
    return " | ".join(CONTACT[k] for k in keys if CONTACT[k])


# ---------- DOCX ----------
def build_docx():
    doc = Document()
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(0.6)
        s.left_margin = s.right_margin = Inches(0.7)
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(10.5)
    style.paragraph_format.space_after = Pt(2)

    def para(text="", bold=False, size=None, align=None, after=2, color=None):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(after)
        if align:
            p.alignment = align
        r = p.add_run(text)
        r.bold = bold
        if size:
            r.font.size = Pt(size)
        if color:
            r.font.color.rgb = color
        return p

    def heading(text):
        p = para(text.upper(), bold=True, size=11.5, after=3, color=RGBColor(0x00, 0x46, 0x3C))
        p.paragraph_format.space_before = Pt(8)
        # bottom border
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        pPr = p._p.get_or_add_pPr()
        bdr = OxmlElement("w:pBdr")
        b = OxmlElement("w:bottom")
        for k, v in {"w:val": "single", "w:sz": "6", "w:space": "1", "w:color": "00463C"}.items():
            b.set(qn(k), v)
        bdr.append(b)
        pPr.append(bdr)

    def bullet(text):
        p = doc.add_paragraph(text, style="List Bullet")
        p.paragraph_format.space_after = Pt(1)

    para(NAME, bold=True, size=20, align=WD_ALIGN_PARAGRAPH.CENTER, after=0)
    para(TITLE, size=11.5, align=WD_ALIGN_PARAGRAPH.CENTER, after=0)
    para(contact_line(), size=10, align=WD_ALIGN_PARAGRAPH.CENTER, after=4)

    heading("Professional Summary")
    para(SUMMARY)

    heading("Technical Skills")
    for label, items in SKILLS:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(1)
        p.add_run(label + ": ").bold = True
        p.add_run(items)

    heading("Experience")
    for ex in EXPERIENCE:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(0)
        p.add_run(ex["role"]).bold = True
        p.add_run(" | " + ex["org"] + " | " + ex["dates"])
        for b in ex["bullets"]:
            bullet(b)

    heading("Projects")
    for pr in PROJECTS:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(0)
        p.add_run(pr["name"]).bold = True
        p.add_run(" | " + pr["stack"]).italic = True
        para(pr["links"], size=9.5, after=1)
        for b in pr["bullets"]:
            bullet(b)

    heading("Additional Software Projects")
    for o in OTHER:
        bullet(o)

    heading("Education")
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.add_run(EDUCATION["degree"]).bold = True
    if EDUCATION["dates"]:
        p.add_run(" | " + EDUCATION["dates"])
    para(EDUCATION["school"])

    heading("Certifications & Training")
    for t in TRAINING:
        bullet(t)

    doc.save(OUT / "Tuba_Younas_Resume.docx")


# ---------- HTML (for PDF) ----------
def build_html():
    e = html.escape
    skills = "".join(f"<p><b>{e(l)}:</b> {e(i)}</p>" for l, i in SKILLS)
    projects = "".join(
        f"<div class='pr'><p><b>{e(p['name'])}</b> | <i>{e(p['stack'])}</i></p>"
        f"<p class='lk'>{e(p['links'])}</p><ul>{''.join(f'<li>{e(b)}</li>' for b in p['bullets'])}</ul></div>"
        for p in PROJECTS
    )
    experience = "".join(
        f"<div class='pr'><p><b>{e(x['role'])}</b> | {e(x['org'])} | {e(x['dates'])}</p>"
        f"<ul>{''.join(f'<li>{e(b)}</li>' for b in x['bullets'])}</ul></div>"
        for x in EXPERIENCE
    )
    other = "".join(f"<li>{e(o)}</li>" for o in OTHER)
    training = "".join(f"<li>{e(t)}</li>" for t in TRAINING)
    dates = f" | {e(EDUCATION['dates'])}" if EDUCATION["dates"] else ""
    page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{e(NAME)} Resume</title>
<style>
@page {{ size: A4; margin: 14mm 16mm; }}
body {{ font-family: Calibri, Arial, sans-serif; font-size: 10.5pt; line-height: 1.35; color: #111; margin: 0; }}
h1 {{ font-size: 20pt; text-align: center; margin: 0; }}
.t {{ text-align: center; font-size: 11.5pt; margin: 2px 0; }}
.c {{ text-align: center; font-size: 10pt; margin-bottom: 6px; }}
h2 {{ font-size: 11.5pt; color: #00463c; text-transform: uppercase; border-bottom: 1px solid #00463c; margin: 10px 0 4px; padding-bottom: 1px; }}
p {{ margin: 0 0 2px; }}
ul {{ margin: 1px 0 2px 18px; padding: 0; }}
li {{ margin-bottom: 1px; }}
.pr {{ margin-top: 5px; }}
.lk {{ font-size: 9.5pt; color: #333; }}
</style></head><body>
<h1>{e(NAME)}</h1><p class="t">{e(TITLE)}</p><p class="c">{e(contact_line())}</p>
<h2>Professional Summary</h2><p>{e(SUMMARY)}</p>
<h2>Technical Skills</h2>{skills}
<h2>Experience</h2>{experience}
<h2>Projects</h2>{projects}
<h2>Additional Software Projects</h2><ul>{other}</ul>
<h2>Education</h2><p><b>{e(EDUCATION['degree'])}</b>{dates}</p><p>{e(EDUCATION['school'])}</p>
<h2>Certifications &amp; Training</h2><ul>{training}</ul>
</body></html>"""
    (OUT / "resume.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build_docx()
    build_html()
    print("Built Tuba_Younas_Resume.docx and resume.html")
