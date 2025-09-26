# Snow Cover Dashboard (HTML + Streamlit)

This repo contains:
- `index.html` — standalone dashboard (Plotly) with an appended 2024 vs 2025 PNG.
- `streamlit_app.py` — serves `index.html` inside Streamlit.
- `requirements.txt`

## Run locally
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Deploy on Streamlit Cloud
1. Push this folder to GitHub.
2. In Streamlit Cloud, select the repo and set **Main file** to `streamlit_app.py`.
3. The app renders the HTML dashboard directly.
