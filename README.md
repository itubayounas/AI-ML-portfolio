# Tuba Younas | AI/ML Engineer Portfolio

Personal portfolio showcasing my machine learning projects:

- **EuroSAT Land Cover Classifier**: satellite image classification with TensorFlow and fine-tuned MobileNetV2 (about 91% test accuracy). [Live demo](https://eurosat-classifier-1799.streamlit.app/)
- **Employee Attrition Prediction System**: explainable ML with scikit-learn and SHAP (0.81 ROC AUC, 0.77 recall). [Live demo](https://employee-attrition-prediction-system1799.streamlit.app/)
- **AcadCare: Student Stress Predictor**: full-stack ML app with React, Express and a Random Forest model. [Code](https://github.com/itubayounas/Student_Stress_Predictor)

## Tech

Plain HTML, CSS and JavaScript, with no build step. Deploys as a static site on Vercel.

## Editing

- Contact details: edit `CONFIG` at the top of `script.js`.
- Resume: edit `resume/build_resume.py`, run `python build_resume.py`, then print `resume/resume.html` to `resume/Tuba_Younas_Resume.pdf`.

## Run locally

```bash
python -m http.server 5500
```

Then open http://localhost:5500.
