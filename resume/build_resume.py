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
TITLE = "AI/ML Engineer | LLM Applications, AI Automation & Full-Stack ML"

CONTACT = {
    "email": "tubayounas205@gmail.com",
    "phone": "+92 325 1195199",
    "location": "Pakistan (Remote)",
    "linkedin": "linkedin.com/in/tuba-younas",
    "github": "github.com/itubayounas",
    "portfolio": "ai-ml-portfolio-chi.vercel.app",
}

SUMMARY = (
    "Full-stack AI/ML engineer who builds and ships AI-powered products end to end in Python and "
    "JavaScript. Hands-on with LLM integration (Llama 4 via Groq API, Gemini 2.5 Flash) and prompt "
    "engineering, AI agents and automation workflows with n8n (agent memory, structured output, MongoDB tools), machine learning and deep learning (scikit-learn, "
    "TensorFlow, SHAP), and production web apps with REST APIs, React and Node.js. Completed an AI & ML "
    "internship at Innoverse and a MERN Stack internship at U Devs. Deployed ML apps reaching about 91% "
    "accuracy on satellite image classification and 0.81 ROC AUC on attrition prediction."
)

SKILLS = [
    ("LLMs & Generative AI", "LLM API integration (Groq, Llama 4, Google Gemini 2.5 Flash), Prompt engineering, "
     "Document text extraction (PDF, DOCX), AI chat assistants"),
    ("AI Agents & Automation", "AI agents (n8n AI Agent node), Agent memory, Structured output parsing, Tool/action routing, "
     "n8n workflow automation, Webhooks, API orchestration, Third-party integrations"),
    ("Programming & APIs", "Python, JavaScript, REST API design, Node.js, Express.js, Model serving behind APIs, JSON"),
    ("Machine Learning", "scikit-learn, Logistic Regression, Random Forest, Clustering (K-Means, DBSCAN), "
     "Class imbalance handling, Model evaluation (Precision, Recall, F1, ROC AUC), Explainable AI (SHAP)"),
    ("Deep Learning", "TensorFlow, Keras, CNNs, Transfer learning, Fine-tuning (MobileNetV2), Image preprocessing"),
    ("Data", "Pandas, NumPy, Feature engineering, Encoding and scaling, Matplotlib, Seaborn, Jupyter, Google Colab"),
    ("Full Stack & Deployment", "React, React Native (Expo), MongoDB, Firebase/Firestore, JWT authentication, "
     "Tailwind CSS, Streamlit, Vercel, Streamlit Community Cloud, Git, GitHub"),
    ("Currently learning", "RAG pipelines, Embeddings, Vector databases, FastAPI"),
]

EXPERIENCE = [
    {
        "role": "MERN Stack Intern (Remote)",
        "org": "U Devs",
        "dates": "Dec 2025 - Feb 2026",
        "bullets": [
            "Built features for scalable web applications with the development team using MongoDB, Express, React and Node.js.",
            "Worked in an agile process with regular team meetings, contributing production-grade features remotely.",
        ],
    },
    {
        "role": "Artificial Intelligence & Machine Learning Intern",
        "org": "Innoverse",
        "dates": "Aug 2025 - Sep 2025",
        "bullets": [
            "Completed a 6-week AI and machine learning internship focused on real-world ML applications, "
            "recognised for strong analytical, technical and problem-solving skills.",
        ],
    },
    {
        "role": "Freelance Full Stack Developer",
        "org": "Self-employed",
        "dates": "2025 - Present",
        "bullets": [
            "Design, build and deploy end-to-end web applications, including NexusCore (inventory management) "
            "and MedVise (healthcare appointments), live on Vercel.",
        ],
    },
]

PROJECTS = [
    {
        "name": "StudyAI: LLM-Powered Study Assistant",
        "stack": "Groq API (Llama 4 Scout), Gemini 2.5 Flash, Prompt engineering, React Native, Firebase",
        "links": "github.com/itubayounas/StudyNova",
        "bullets": [
            "Built an AI study assistant that turns uploaded PDF, DOCX and text notes into quizzes, flashcards "
            "and a conversational tutor using Llama 4 Scout through the Groq API.",
            "Used Gemini 2.5 Flash to extract text from uploaded documents as input for LLM generation.",
            "Designed prompts that generate multiple-choice quizzes and flashcards from study material, "
            "and added SM-2 spaced repetition for revision.",
            "Stored user data and sessions in Firebase Firestore; built Android releases with Expo EAS.",
        ],
    },
    {
        "name": "AI Agent Database Assistant (n8n)",
        "stack": "n8n AI Agent, Groq LLM, Agent memory, Structured output parser, MongoDB, Webhooks",
        "links": "",
        "bullets": [
            "Built an AI agent that accepts natural-language requests through a webhook API and performs the "
            "matching database operation.",
            "Configured an n8n AI Agent with a Groq chat model, conversation memory and a structured output "
            "parser that converts LLM responses into machine-readable actions.",
            "Routed parsed actions with a Switch node to insert, find, update or delete documents in MongoDB, "
            "returning results through Respond to Webhook.",
            "Built further n8n automations for app integrations, notifications and API orchestration.",
        ],
    },
    {
        "name": "AcadCare: Full-Stack ML Stress Predictor",
        "stack": "Python, scikit-learn, Node.js, Express, React, Tailwind CSS",
        "links": "github.com/itubayounas/Student_Stress_Predictor",
        "bullets": [
            "Built a full-stack AI application that predicts student stress (low, medium, high) from survey responses.",
            "Served a Random Forest model behind a Node.js/Express REST API that runs the Python model and returns JSON to a React front end.",
            "Preprocessed survey data with one-hot encoding and a saved preprocessing pipeline; validated inputs against model features.",
        ],
    },
    {
        "name": "Employee Attrition Prediction System (Explainable AI)",
        "stack": "Python, scikit-learn, SHAP, Pandas, Streamlit",
        "links": "employee-attrition-prediction-system1799.streamlit.app | github.com/itubayounas/Employee_Attrition_Prediction",
        "bullets": [
            "Trained a class-balanced Logistic Regression on the IBM HR dataset (1,470 employees, 34 features).",
            "Optimized for recall on leavers: 0.77 recall, 0.81 ROC AUC and 75.2% accuracy on a 20% holdout set.",
            "Added SHAP explanations per prediction and turned top risk drivers into automated retention recommendations and a downloadable report.",
        ],
    },
    {
        "name": "EuroSAT Land Cover Classifier (Deep Learning)",
        "stack": "Python, TensorFlow, Keras, MobileNetV2, Streamlit",
        "links": "eurosat-classifier-1799.streamlit.app | github.com/itubayounas/EuroSAT-Classifier",
        "bullets": [
            "Classified Sentinel-2 satellite images into 10 land-cover classes (27,000-image EuroSAT dataset).",
            "Improved test accuracy from 85% (custom CNN) to about 91% with transfer learning and fine-tuning of MobileNetV2.",
            "Deployed to production as a Streamlit web app with confidence scores and top-3 predictions.",
        ],
    },
]

OTHER = [
    "NexusCore: MERN inventory platform with authentication and analytics dashboards (nexus-core-frontened.vercel.app).",
    "MedVise: MERN healthcare app with JWT login and appointment flow (med-vise-frontened.vercel.app).",
    "Iris Clustering: compared K-Means, Agglomerative and DBSCAN; best silhouette score 0.55.",
]

EDUCATION = {
    "degree": "Bachelor of Science in Computer Science",
    "school": "Khawaja Fareed University of Engineering and Information Technology (KFUEIT), Rahim Yar Khan",
    "dates": "",  # e.g. "2022 - 2026"
    "honors": "Two academic excellence certificates awarded by KFUEIT",
}

TRAINING = [
    "AI & Machine Learning Internship Certificate, Innoverse (Sep 2025)",
    "Artificial Intelligence & Machine Learning Course (4 weeks), Skillify (Sep 2025)",
    "MERN Stack Internship, U Devs (Dec 2025 - Feb 2026)",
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
        if pr["links"]:
            para(pr["links"], size=9.5, after=1)
        for b in pr["bullets"]:
            bullet(b)

    heading("Additional Projects")
    for o in OTHER:
        bullet(o)

    heading("Education")
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.add_run(EDUCATION["degree"]).bold = True
    if EDUCATION["dates"]:
        p.add_run(" | " + EDUCATION["dates"])
    para(EDUCATION["school"])
    if EDUCATION.get("honors"):
        bullet(EDUCATION["honors"])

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
        + (f"<p class='lk'>{e(p['links'])}</p>" if p["links"] else "")
        + f"<ul>{''.join(f'<li>{e(b)}</li>' for b in p['bullets'])}</ul></div>"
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
    honors = f"<ul><li>{e(EDUCATION['honors'])}</li></ul>" if EDUCATION.get("honors") else ""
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
<h2>Additional Projects</h2><ul>{other}</ul>
<h2>Education</h2><p><b>{e(EDUCATION['degree'])}</b>{dates}</p><p>{e(EDUCATION['school'])}</p>{honors}
<h2>Certifications &amp; Training</h2><ul>{training}</ul>
</body></html>"""
    (OUT / "resume.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build_docx()
    build_html()
    print("Built Tuba_Younas_Resume.docx and resume.html")
