import base64
import html
import json
import pickle
import time
from pathlib import Path
from urllib.parse import quote

import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
import streamlit.components.v1 as components
from huggingface_hub import hf_hub_download

from showcase import render_showcase

BASE_DIR = Path(__file__).resolve().parent
HF_REPO_ID = "mustafa-can-s-tech/4th-qube-become-a-pro"
GITHUB_REPO_ID = "mustafa-can-s-tech/4th-qube-become-a-pro-app"
LICENSE_LABEL = "CC BY-NC-ND 4.0"

from PIL import Image

FAVICON_PATH = BASE_DIR / "4th qube square.jpeg"

def _load_page_icon():
    if not FAVICON_PATH.is_file():
        return "💠"
    try:
        with Image.open(FAVICON_PATH) as img:
            icon = img.convert("RGBA")
            icon.thumbnail((128, 128))
            return icon
    except Exception:
        return str(FAVICON_PATH)


st.set_page_config(
    page_title="4TH QUBE Become A Pro",
    page_icon=_load_page_icon(),
    layout="wide",
    initial_sidebar_state="collapsed",
)

CRITICAL_NAV_HIDE_CSS = """<style>
div[class*="st-key-_qube_nav_bridge"],
div[class*="st-key-_go_"],
div[class*="st-key-qube_go"],
div[class*="st-key-_qube_nav_bridge"] button,
div[class*="st-key-_go_"] button,
div[class*="st-key-qube_go"] button {
  position: fixed !important;
  left: -9999px !important;
  top: -9999px !important;
  width: 0 !important;
  height: 0 !important;
  min-width: 0 !important;
  min-height: 0 !important;
  max-width: 0 !important;
  max-height: 0 !important;
  margin: 0 !important;
  padding: 0 !important;
  border: 0 !important;
  opacity: 0 !important;
  visibility: hidden !important;
  pointer-events: none !important;
  overflow: hidden !important;
  z-index: -1 !important;
  clip: rect(0, 0, 0, 0) !important;
  clip-path: inset(50%) !important;
}
div[data-testid="stElementContainer"]:has(div[class*="st-key-_qube_nav_bridge"]),
div[data-testid="stElementContainer"]:has(div[class*="st-key-_go_"]),
div[data-testid="stElementContainer"]:has(div[class*="st-key-qube_go"]),
div.element-container:has(div[class*="st-key-_qube_nav_bridge"]),
div.element-container:has(div[class*="st-key-_go_"]),
div.element-container:has(div[class*="st-key-qube_go"]) {
  position: fixed !important;
  left: -9999px !important;
  top: -9999px !important;
  width: 0 !important;
  height: 0 !important;
  margin: 0 !important;
  padding: 0 !important;
  opacity: 0 !important;
  visibility: hidden !important;
  pointer-events: none !important;
  overflow: hidden !important;
  z-index: -1 !important;
}
</style>"""

st.markdown(CRITICAL_NAV_HIDE_CSS, unsafe_allow_html=True)

ID_TO_PROJECT_KEY = {
    "01": "titanic",
    "02": "spaceship",
    "03": "tps_apr_2021",
    "04": "forest_cover",
    "05": "leaf",
    "06": "dont_overfit",
    "07": "tps_mar_2021",
    "08": "sf_crime",
    "09": "otto",
    "10": "santander",
    "11": "disaster_tweets",
    "12": "popcorn",
    "13": "spooky",
    "14": "digit",
    "15": "tmdb",
    "16": "mercedes",
    "17": "tps_jan_2021",
    "18": "nyc_taxi",
    "19": "bike_sharing",
    "20": "store_sales",
}

PROJECT_DETAIL_META = {
    "titanic": {
        "metric": "Accuracy",
        "algorithm": "Gradient Boosting",
        "validation_score": "85.41% (CV Accuracy)",
        "summary": "Leak-free survival classification using passenger demographics, ticket fares, and family dynamics.",
    },
    "spaceship": {
        "metric": "Accuracy",
        "algorithm": "Gradient Boosting",
        "validation_score": "81.05% (CV Accuracy)",
        "summary": "Interdimensional transport prediction based on passenger cabin location, cryosleep, and luxury spending.",
    },
    "tps_apr_2021": {
        "metric": "Accuracy",
        "algorithm": "HistGradientBoosting",
        "validation_score": "78.31% (CV Accuracy)",
        "summary": "Large-scale synthetic tabular survival classification optimized with gradient boosting and ticket prefix features.",
    },
    "forest_cover": {
        "metric": "Accuracy",
        "algorithm": "Extra Trees",
        "validation_score": "88.62% (Val Accuracy)",
        "summary": "Multi-class cartographic forest cover classification from terrain elevation, slope, and soil type features.",
    },
    "leaf": {
        "metric": "Log Loss",
        "algorithm": "Logistic Regression",
        "validation_score": "0.0252 (CV Log Loss)",
        "summary": "Botanical species identification across 99 classes combining margin, shape, and texture feature vectors.",
    },
    "dont_overfit": {
        "metric": "ROC AUC",
        "algorithm": "Logistic Regression (L1)",
        "validation_score": "0.8482 (CV ROC AUC)",
        "summary": "High-dimensional binary classification on 300 continuous features using regularized L1 models to prevent overfitting.",
    },
    "tps_mar_2021": {
        "metric": "ROC AUC",
        "algorithm": "HistGradientBoosting",
        "validation_score": "0.8919 (Val ROC AUC)",
        "summary": "High-cardinality categorical and continuous feature modeling using out-of-fold target encoding and boosting.",
    },
    "sf_crime": {
        "metric": "Log Loss",
        "algorithm": "XGBClassifier",
        "validation_score": "2.2385 (Val Log Loss)",
        "summary": "Multi-class spatiotemporal crime category prediction across 39 classes using police district and coordinate features.",
    },
    "otto": {
        "metric": "Log Loss",
        "algorithm": "XGBClassifier",
        "validation_score": "0.4517 (Val Log Loss)",
        "summary": "Multi-class e-commerce product categorization across 9 classes using engineered count aggregations and XGBoost.",
    },
    "santander": {
        "metric": "ROC AUC",
        "algorithm": "XGBClassifier",
        "validation_score": "0.8414 (CV ROC AUC)",
        "summary": "Imbalanced banking customer satisfaction prediction leveraging feature selection and tuned tree ensembles.",
    },
    "disaster_tweets": {
        "metric": "F1 Score",
        "algorithm": "Complement Naive Bayes",
        "validation_score": "0.7607 (CV F1 Score)",
        "summary": "Real-time disaster tweet classification combining negation-aware lemmatization, TF-IDF, and Complement Naive Bayes.",
    },
    "popcorn": {
        "metric": "ROC AUC",
        "algorithm": "Calibrated Linear SVC",
        "validation_score": "0.9629 (CV ROC AUC)",
        "summary": "IMDb movie review sentiment analysis trained on 100,000 labeled and unlabeled reviews using Calibrated Linear SVC.",
    },
    "spooky": {
        "metric": "Log Loss",
        "algorithm": "Complement Naive Bayes",
        "validation_score": "0.3634 (CV Log Loss)",
        "summary": "Stylometric authorship attribution distinguishing Poe, Lovecraft, and Shelley via punctuation frequencies and TF-IDF.",
    },
    "digit": {
        "metric": "Accuracy",
        "algorithm": "CNN (Data Augmented)",
        "validation_score": "99.49% (Val Accuracy)",
        "summary": "Handwritten digit recognition using a data-augmented Convolutional Neural Network (CNN) architecture.",
    },
    "tmdb": {
        "metric": "RMSLE",
        "algorithm": "XGBRegressor",
        "validation_score": "1.6830 (CV RMSLE)",
        "summary": "Worldwide movie box office revenue forecasting combining studio metadata, cast counts, and SVD text embeddings.",
    },
    "mercedes": {
        "metric": "R2 Score",
        "algorithm": "XGBRegressor",
        "validation_score": "0.5916 (CV R2 Score)",
        "summary": "Vehicle testing bench duration regression utilizing target encoding and TruncatedSVD dimensionality reduction.",
    },
    "tps_jan_2021": {
        "metric": "RMSE",
        "algorithm": "XGBRegressor",
        "validation_score": "0.6989 (Val RMSE)",
        "summary": "Continuous multimodal target regression modeled with PCA components, KMeans distances, and tuned XGBoost.",
    },
    "nyc_taxi": {
        "metric": "RMSLE",
        "algorithm": "XGBRegressor",
        "validation_score": "0.2890 (Val RMSLE)",
        "summary": "Urban trip duration forecasting integrating Haversine distances, bearing angles, and MiniBatchKMeans spatial clusters.",
    },
    "bike_sharing": {
        "metric": "RMSLE",
        "algorithm": "XGBRegressor",
        "validation_score": "0.2880 (Val RMSLE)",
        "summary": "Hourly bike rental demand forecasting using cyclical time transformations, rush-hour indicators, and weather comfort indices.",
    },
    "store_sales": {
        "metric": "RMSLE",
        "algorithm": "XGBRegressor",
        "validation_score": "0.4059 (Val RMSLE)",
        "summary": "Multi-store retail sales forecasting leveraging 16-day horizon lag features, rolling statistics, oil prices, and payday signals.",
    },
}

DETAIL_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
  --q-bg: #060A13;
  --q-surface: #0C1322;
  --q-border: rgba(148, 163, 184, 0.16);
  --q-silver: #E2E8F0;
  --q-muted: #94A3B8;
  --q-blue: #38BDF8;
}

html, body, [data-testid="stAppViewContainer"] {
  background-color: var(--q-bg) !important;
  color: var(--q-silver) !important;
  font-family: 'Inter', sans-serif;
}

header[data-testid="stHeader"],
footer:not(.site-footer),
#MainMenu,
[data-testid="stToolbar"] {
  visibility: hidden !important;
  height: 0 !important;
  min-height: 0 !important;
}

.block-container {
  max-width: 1240px !important;
  padding-top: 2rem !important;
  padding-bottom: 4rem !important;
}

.q-detail-card {
  background: linear-gradient(160deg, rgba(15, 23, 42, 0.92), rgba(6, 10, 19, 0.96));
  border: 1px solid var(--q-border);
  border-radius: 20px;
  padding: 28px 32px;
  margin-bottom: 20px;
}

.q-eyebrow {
  font-family: 'Space Grotesk', sans-serif;
  font-size: 0.72rem;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--q-blue);
  margin-bottom: 8px;
}

.q-detail-title {
  font-family: 'Space Grotesk', sans-serif;
  font-size: clamp(1.6rem, 3vw, 2.5rem);
  font-weight: 700;
  letter-spacing: -0.03em;
  color: #F8FAFC;
  margin: 0 0 10px 0;
  line-height: 1.1;
}

.q-kpi-box {
  background: rgba(12, 19, 34, 0.85);
  border: 1px solid var(--q-border);
  border-radius: 16px;
  padding: 16px 20px;
  min-height: 98px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.q-kpi-label {
  font-size: 0.72rem;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  color: var(--q-muted);
}

.q-kpi-val {
  font-family: 'Space Grotesk', sans-serif;
  font-size: clamp(0.95rem, 1.32vw, 1.14rem);
  font-weight: 600;
  color: #F8FAFC;
  line-height: 1.28;
  margin-top: 8px;
}

.stButton > button,
.stFormSubmitButton > button {
  background: rgba(15, 23, 42, 0.85) !important;
  color: #E2E8F0 !important;
  border: 1px solid rgba(148, 163, 184, 0.28) !important;
  border-radius: 999px !important;
  padding: 0.45rem 1.25rem !important;
  transition: all 0.25s ease !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
  border-color: #38BDF8 !important;
  color: #FFFFFF !important;
  box-shadow: 0 0 24px rgba(56, 189, 248, 0.22) !important;
}

/* Hidden buttons bridging card clicks from showcase.py */
.q-arch-list {
  list-style: disc;
  padding-left: 1.35rem;
  margin: 0.4rem 0 0.6rem;
  display: flex;
  flex-direction: column;
  gap: 10px;
  color: #CBD5E1;
  font-size: 0.96rem;
  line-height: 1.55;
}
.q-arch-list strong {
  color: #F8FAFC;
  font-weight: 600;
}
.q-arch-list a {
  color: #38BDF8 !important;
  text-decoration: none !important;
  overflow-wrap: anywhere;
  transition: color 0.2s ease, text-shadow 0.2s ease;
}
.q-arch-list a:hover {
  color: #FFFFFF !important;
  text-shadow: 0 0 12px rgba(255, 255, 255, 0.38);
}

footer.site-footer {
  visibility: visible !important;
  height: auto !important;
  min-height: 0 !important;
  margin-top: 56px;
  padding: 28px 0 8px;
  border-top: 1px solid rgba(148, 163, 184, 0.16);
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 20px;
  font-family: 'Inter', sans-serif;
  font-size: 0.85rem;
  color: #94A3B8;
}
footer.site-footer .footer-brand {
  font-family: 'Space Grotesk', sans-serif;
  font-weight: 600;
  letter-spacing: -0.01em;
  color: #F8FAFC;
}
footer.site-footer .footer-sub {
  color: #94A3B8;
  font-weight: 400;
}
footer.site-footer .footer-links {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 20px;
}
footer.site-footer .footer-links a {
  color: #94A3B8 !important;
  text-decoration: none !important;
  transition: color 0.2s ease, text-shadow 0.2s ease;
}
footer.site-footer .footer-links a:hover {
  color: #FFFFFF !important;
  text-shadow: 0 0 12px rgba(255, 255, 255, 0.45);
}
@media (max-width: 720px) {
  footer.site-footer {
    flex-direction: column;
    align-items: flex-start;
    gap: 14px;
  }
  footer.site-footer .footer-links {
    gap: 14px 18px;
  }
}
"""

DETAIL_INTRO_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap" rel="stylesheet" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 100%;
    height: 100%;
    overflow: hidden;
    background: transparent;
    font-family: 'Space Grotesk', -apple-system, BlinkMacSystemFont, sans-serif;
  }
  #preloader {
    position: fixed;
    inset: 0;
    z-index: 9999;
    background: #02050B;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    opacity: 1;
    transition: opacity 0.48s cubic-bezier(0.22, 1, 0.36, 1);
  }
  #preloader.fade-bg {
    opacity: 0;
  }
  #preloader.hidden {
    opacity: 0;
    pointer-events: none;
    visibility: hidden;
  }
  .preloader-center {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 20px;
    will-change: transform, opacity, filter;
    transition: transform 0.68s cubic-bezier(0.7, 0, 0.2, 1),
                opacity 0.50s ease,
                filter 0.68s ease;
  }
  #preloader.zoom-out .preloader-center {
    transform: scale(15);
    opacity: 0;
    filter: blur(5px);
  }
  .preloader-logo-box {
    width: 112px;
    height: 112px;
    display: flex;
    align-items: center;
    justify-content: center;
    filter: drop-shadow(0 0 28px rgba(56, 189, 248, 0.40));
  }
  .preloader-logo-box img {
    width: 100%;
    height: 100%;
    object-fit: contain;
    border-radius: 18px;
  }
  .preloader-bar-track {
    width: 168px;
    height: 4px;
    border-radius: 999px;
    background: rgba(148, 163, 184, 0.2);
    overflow: hidden;
  }
  .preloader-bar-fill {
    width: 0%;
    height: 100%;
    background: linear-gradient(90deg, #94A3B8, #FFFFFF, #38BDF8);
  }
  .preloader-subtag {
    font-size: 0.68rem;
    letter-spacing: 0.24em;
    text-transform: uppercase;
    color: rgba(148, 163, 184, 0.72);
    margin-top: -6px;
  }
  .preloader-brand-corner {
    position: absolute;
    left: clamp(24px, 4vw, 56px);
    bottom: clamp(18px, 3vw, 38px);
    display: flex;
    align-items: baseline;
    gap: clamp(12px, 2vw, 28px);
    color: #FFFFFF;
    user-select: none;
    transition: transform 0.38s ease, opacity 0.34s ease;
  }
  #preloader.zoom-out .preloader-brand-corner {
    transform: translateY(24px);
    opacity: 0;
  }
  .preloader-brand-text {
    font-size: clamp(2.1rem, 6.2vw, 5.2rem);
    font-weight: 700;
    letter-spacing: -0.045em;
    line-height: 0.9;
  }
  .preloader-pct {
    font-size: clamp(1.3rem, 3vw, 2.4rem);
    font-weight: 400;
    color: rgba(148, 163, 184, 0.85);
    font-variant-numeric: tabular-nums;
  }
</style>
</head>
<body>
  <div id="preloader" aria-label="4TH QUBE Transition">
    <div class="preloader-center">
      <div class="preloader-logo-box" id="logo-box"></div>
      <div class="preloader-bar-track">
        <div class="preloader-bar-fill" id="bar-fill"></div>
      </div>
      <div class="preloader-subtag" id="subtag"></div>
    </div>
    <div class="preloader-brand-corner">
      <div class="preloader-brand-text">4TH QUBE</div>
      <div class="preloader-pct" id="pct-text">00</div>
    </div>
  </div>
<script>
(function () {
  "use strict";
  const TOKEN = __TOKEN_JSON__;
  const PROJECT_TAG = __PROJECT_TAG_JSON__;
  const LOGO_URL = __LOGO_URL_JSON__;
  const STORAGE_KEY = "qube_detail_intro_" + TOKEN;

  let fe = null;
  try { fe = window.frameElement; } catch (e) {}

  function dismissFrame() {
    const pre = document.getElementById("preloader");
    if (pre) pre.classList.add("hidden");
    if (fe) {
      fe.style.pointerEvents = "none";
      fe.style.display = "none";
    }
  }

  let alreadyPlayed = false;
  try { alreadyPlayed = sessionStorage.getItem(STORAGE_KEY) === "1"; } catch (e) {}
  if (alreadyPlayed) {
    dismissFrame();
    return;
  }

  if (fe) {
    Object.assign(fe.style, {
      position: "fixed",
      inset: "0",
      width: "100vw",
      height: "100vh",
      border: "none",
      margin: "0",
      padding: "0",
      zIndex: "99999",
      background: "transparent",
      pointerEvents: "auto"
    });
  }

  function buildLogoSVG() {
    return (
      '<svg viewBox="0 0 120 120" width="110" height="110" xmlns="http://www.w3.org/2000/svg">' +
      '<defs>' +
      '<linearGradient id="qdSilver" x1="0%" y1="0%" x2="100%" y2="100%">' +
      '<stop offset="0%" stop-color="#FFFFFF"/><stop offset="48%" stop-color="#CBD5E1"/><stop offset="100%" stop-color="#64748B"/>' +
      '</linearGradient>' +
      '<linearGradient id="qdBlue" x1="0%" y1="0%" x2="100%" y2="100%">' +
      '<stop offset="0%" stop-color="#93C5FD"/><stop offset="55%" stop-color="#2563EB"/><stop offset="100%" stop-color="#0EA5E9"/>' +
      '</linearGradient>' +
      '</defs>' +
      '<polygon points="60,12 100,35 100,82 60,105 20,82 20,35" fill="none" stroke="url(#qdSilver)" stroke-width="6.5" stroke-linejoin="round"/>' +
      '<polyline points="20,35 60,58 100,35" fill="none" stroke="url(#qdSilver)" stroke-width="4.5" stroke-linejoin="round"/>' +
      '<line x1="60" y1="58" x2="60" y2="105" stroke="url(#qdSilver)" stroke-width="4.5"/>' +
      '<polygon points="60,30 82,43 82,70 60,83 38,70 38,43" fill="none" stroke="url(#qdBlue)" stroke-width="3.6" stroke-linejoin="round"/>' +
      '<line x1="60" y1="12" x2="60" y2="30" stroke="url(#qdBlue)" stroke-width="2.6"/>' +
      '<line x1="100" y1="35" x2="82" y2="43" stroke="url(#qdBlue)" stroke-width="2.6"/>' +
      '<line x1="20" y1="35" x2="38" y2="43" stroke="url(#qdBlue)" stroke-width="2.6"/>' +
      '<line x1="100" y1="82" x2="82" y2="70" stroke="url(#qdBlue)" stroke-width="2.6"/>' +
      '<line x1="20" y1="82" x2="38" y2="70" stroke="url(#qdBlue)" stroke-width="2.6"/>' +
      '<line x1="60" y1="105" x2="60" y2="83" stroke="url(#qdBlue)" stroke-width="2.6"/>' +
      '<path d="M 68 82 C 84 82, 92 98, 110 100 C 96 108, 76 102, 66 90 Z" fill="url(#qdSilver)"/>' +
      '</svg>'
    );
  }

  const logoBox = document.getElementById("logo-box");
  if (LOGO_URL) {
    const img = document.createElement("img");
    img.src = LOGO_URL;
    img.alt = "4TH QUBE";
    img.onerror = function () { logoBox.innerHTML = buildLogoSVG(); };
    logoBox.appendChild(img);
  } else {
    logoBox.innerHTML = buildLogoSVG();
  }

  document.getElementById("subtag").textContent = PROJECT_TAG;

  const preloader = document.getElementById("preloader");
  const barEl = document.getElementById("bar-fill");
  const pctEl = document.getElementById("pct-text");
  const start = performance.now();
  const duration = 820;

  function tick(now) {
    const t = Math.min(1, (now - start) / duration);
    const eased = 1 - Math.pow(1 - t, 3);
    const pct = Math.round(eased * 100);
    barEl.style.width = pct + "%";
    pctEl.textContent = String(pct).padStart(2, "0");

    if (t < 1) {
      requestAnimationFrame(tick);
    } else {
      try { sessionStorage.setItem(STORAGE_KEY, "1"); } catch (e) {}
      setTimeout(function () {
        preloader.classList.add("zoom-out");
        setTimeout(function () {
          preloader.classList.add("fade-bg");
        }, 110);
        setTimeout(dismissFrame, 620);
      }, 90);
    }
  }
  requestAnimationFrame(tick);
})();
</script>
</body>
</html>
"""


def _load_logo_data_uri() -> str:
    for name, mime in [
        ("logo.png", "image/png"),
        ("logo.jpg", "image/jpeg"),
        ("logo.jpeg", "image/jpeg"),
        ("logo.webp", "image/webp"),
    ]:
        path = BASE_DIR / name
        if path.exists():
            encoded = base64.b64encode(path.read_bytes()).decode("ascii")
            return f"data:{mime};base64,{encoded}"
    return ""


def _resolve_project_key(project: dict) -> str:
    combined = f"{project.get('slug', '')} {project.get('title', '')} {project.get('folder', '')}".lower()
    if "spaceship" in combined:
        return "spaceship"
    if "titanic" in combined:
        return "titanic"
    if "apr" in combined and ("2021" in combined or "tps" in combined or "tabular" in combined):
        return "tps_apr_2021"
    if "forest" in combined or "cover type" in combined:
        return "forest_cover"
    if "leaf" in combined:
        return "leaf"
    if "overfit" in combined:
        return "dont_overfit"
    if "mar" in combined and ("2021" in combined or "tps" in combined or "tabular" in combined):
        return "tps_mar_2021"
    if "francisco" in combined or "sf-crime" in combined or "crime" in combined:
        return "sf_crime"
    if "otto" in combined:
        return "otto"
    if "santander" in combined:
        return "santander"
    if "disaster" in combined or "tweet" in combined:
        return "disaster_tweets"
    if "popcorn" in combined or "bag of words" in combined or "bags-of-popcorn" in combined:
        return "popcorn"
    if "spooky" in combined or "author" in combined:
        return "spooky"
    if "digit" in combined or "recognizer" in combined or "mnist" in combined:
        return "digit"
    if "tmdb" in combined or "box office" in combined or "box-office" in combined:
        return "tmdb"
    if "mercedes" in combined or "greener" in combined:
        return "mercedes"
    if "jan" in combined and ("2021" in combined or "tps" in combined or "tabular" in combined):
        return "tps_jan_2021"
    if "taxi" in combined or "nyc" in combined:
        return "nyc_taxi"
    if "bike" in combined or "sharing" in combined:
        return "bike_sharing"
    if "store" in combined or "sales" in combined:
        return "store_sales"
    return ID_TO_PROJECT_KEY.get(str(project.get("id", "")).zfill(2), "")


def _render_detail_intro(intro_token: str, project_tag: str) -> None:
    logo_url = _load_logo_data_uri()
    intro_html = (
        DETAIL_INTRO_TEMPLATE
        .replace("__TOKEN_JSON__", json.dumps(intro_token))
        .replace("__PROJECT_TAG_JSON__", json.dumps(project_tag))
        .replace("__LOGO_URL_JSON__", json.dumps(logo_url))
    )
    components.html(intro_html, height=0, scrolling=False)


@st.cache_data
def load_registry() -> tuple[list[dict], dict[str, dict]]:
    raw = (BASE_DIR / "projects.json").read_text(encoding="utf-8")
    items = json.loads(raw)
    by_slug = {item["slug"]: item for item in items}
    return items, by_slug


def _load_artifact(local_path: str):
    if local_path.endswith(".keras"):
        try:
            import keras
            return keras.models.load_model(local_path)
        except ImportError:
            import tensorflow as tf
            return tf.keras.models.load_model(local_path)
    try:
        return joblib.load(local_path)
    except Exception:
        with open(local_path, "rb") as f:
            return pickle.load(f)


@st.cache_resource(show_spinner=False)
def load_project_bundle(folder: str, files_items: tuple[tuple[str, str], ...]) -> dict:
    """Downloads and caches artifacts only for the selected project from Hugging Face Hub."""
    bundle = {}
    for role, filename in files_items:
        repo_path = f"{folder}/{filename}"
        local_path = hf_hub_download(
            repo_id=HF_REPO_ID,
            filename=repo_path,
            repo_type="model",
        )
        bundle[role] = _load_artifact(local_path)
    return bundle


def _extract_feature_names(features_obj) -> list[str]:
    if isinstance(features_obj, dict):
        return [str(k) for k in features_obj.keys()]
    if isinstance(features_obj, (list, tuple, pd.Index, np.ndarray)):
        return [str(x) for x in list(features_obj)]
    return []


def _format_prob_chart(labels: list[str], probs: np.ndarray, title: str):
    df = pd.DataFrame({"Class": [str(x) for x in labels], "Probability": probs})
    df = df.sort_values("Probability", ascending=False).head(10)
    fig = px.bar(
        df,
        x="Class",
        y="Probability",
        title=title,
        text_auto=".3f",
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#E2E8F0",
        yaxis_range=[0, 1.05],
        margin=dict(l=12, r=12, t=42, b=12),
    )
    fig.update_traces(marker_color="#38BDF8")
    return fig


def _render_nlp_demo(slug: str, bundle: dict) -> None:
    sample_defaults = {
        "disaster-tweets": "Major earthquake reported near the coast, emergency teams deployed.",
        "bags-of-popcorn": "An outstanding film with brilliant acting and unforgettable cinematography.",
        "spooky-author": "It was a dark and dreary night within the silent chambers of the decaying manor.",
    }
    with st.form(f"nlp_form_{slug}"):
        user_text = st.text_area(
            "Text to evaluate (English)",
            value=sample_defaults.get(slug, ""),
            height=130,
        )
        submitted = st.form_submit_button("Generate Live Prediction")

    if not submitted or not user_text.strip():
        return

    try:
        model = bundle["model"]
        if slug == "disaster-tweets":
            X = [user_text]
        elif slug == "bags-of-popcorn":
            X = bundle["tfidf"].transform([user_text])
        elif slug == "spooky-author":
            from scipy.sparse import hstack
            Xw = bundle["word_tfidf"].transform([user_text])
            Xc = bundle["char_tfidf"].transform([user_text])
            X = hstack([Xw, Xc])
        else:
            X = [user_text]

        pred = model.predict(X)
        pred_val = pred[0]
        encoder = bundle.get("encoder")
        if encoder is not None and hasattr(encoder, "inverse_transform"):
            pred_label = encoder.inverse_transform([pred_val])[0]
            class_labels = list(encoder.classes_)
        else:
            pred_label = pred_val
            class_labels = list(getattr(model, "classes_", []))

        st.success(f"Prediction Result: **{pred_label}**")

        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(X)[0]
            if len(class_labels) != len(probs):
                class_labels = [f"Class {i}" for i in range(len(probs))]
            st.plotly_chart(
                _format_prob_chart(class_labels, probs, "Class Probability Distribution"),
                use_container_width=True,
            )
    except Exception as exc:
        st.error(f"Preprocessing or shape mismatch during inference: {exc}")
        st.caption(
            "Matching the exact custom text-cleaning and vectorization sequence from the "
            "source notebook ensures full inference compatibility."
        )


def _render_vision_demo(bundle: dict) -> None:
    from PIL import Image, ImageOps

    col_up, col_opt = st.columns([3, 2])
    with col_up:
        uploaded = st.file_uploader(
            "Upload a digit image (PNG / JPG)",
            type=["png", "jpg", "jpeg"],
        )
    with col_opt:
        invert = st.checkbox(
            "Invert colors (dark stroke on white paper)",
            value=True,
        )

    if not uploaded:
        st.caption("Upload a clean single-digit image (0–9) to run inference with the CNN model.")
        return

    try:
        model = bundle["model"]
        img = Image.open(uploaded).convert("L")
        if invert:
            img = ImageOps.invert(img)
        img_resized = img.resize((28, 28))

        arr = np.asarray(img_resized, dtype="float32") / 255.0
        in_shape = model.input_shape
        if isinstance(in_shape, list):
            in_shape = in_shape[0]

        if len(in_shape) == 4:
            tensor = arr.reshape(1, 28, 28, 1)
        elif len(in_shape) == 3:
            tensor = arr.reshape(1, 28, 28)
        else:
            tensor = arr.reshape(1, 784)

        probs = np.asarray(model.predict(tensor, verbose=0)[0], dtype="float64")
        pred_digit = int(np.argmax(probs))

        c_img, c_res = st.columns([1, 2.5])
        with c_img:
            st.image(img_resized.resize((196, 196)), caption="Input 28×28 tensor")
        with c_res:
            st.success(f"Predicted Digit: **{pred_digit}** (Confidence: **{probs[pred_digit] * 100:.2f}%**)")
            st.plotly_chart(
                _format_prob_chart([str(i) for i in range(len(probs))], probs, "0–9 Class Probabilities"),
                use_container_width=True,
            )
    except Exception as exc:
        st.error(f"Image inference failed: {exc}")


def _render_tabular_demo(project: dict, bundle: dict) -> None:
    slug = project["slug"]
    feat_names = _extract_feature_names(bundle.get("features"))

    if not feat_names:
        st.info("No feature schema artifact was found for this project. Connect input order from the GitHub notebook.")
        return

    st.caption(
        f"The feature schema loaded from Hugging Face defines **{len(feat_names)} columns**. "
        "Edit the single row below or upload a CSV file to generate a prediction."
    )

    if len(feat_names) > 40:
        st.info(
            f"This model expects **{len(feat_names)} features**; uploading a CSV matching "
            "the feature schema is more practical than filling a manual form."
        )
        csv_file = st.file_uploader("Upload test CSV row", type=["csv"], key=f"csv_{slug}")
        if csv_file is not None:
            df_in = pd.read_csv(csv_file).reindex(columns=feat_names, fill_value=0)
            submitted = st.button("Generate Prediction for First CSV Row", key=f"run_csv_{slug}")
        else:
            df_in = None
            submitted = False
    else:
        with st.form(f"tab_form_{slug}"):
            template_df = pd.DataFrame([{col: 0.0 for col in feat_names}])
            df_in = st.data_editor(
                template_df,
                num_rows="fixed",
                use_container_width=True,
                key=f"editor_{slug}",
            )
            submitted = st.form_submit_button("Run Model Prediction")

    if not submitted or df_in is None:
        return

    try:
        X = df_in.iloc[[0]]
        if slug == "bike-sharing":
            c_pred = float(bundle["model_casual"].predict(X)[0])
            r_pred = float(bundle["model_registered"].predict(X)[0])
            t_pred = float(bundle["model_count"].predict(X)[0])
            m1, m2, m3 = st.columns(3)
            m1.metric("Casual Forecast", f"{max(0.0, c_pred):.1f}")
            m2.metric("Registered Forecast", f"{max(0.0, r_pred):.1f}")
            m3.metric("Count Forecast", f"{max(0.0, t_pred):.1f}")
        else:
            model = bundle["model"]
            pred_val = model.predict(X)[0]
            encoder = bundle.get("encoder")
            if encoder is not None and hasattr(encoder, "inverse_transform"):
                try:
                    pred_val = encoder.inverse_transform([pred_val])[0]
                except Exception:
                    pass
            st.success(f"Raw Model Prediction: **{pred_val}**")
            if hasattr(model, "predict_proba"):
                probs = model.predict_proba(X)[0]
                labels = (
                    list(encoder.classes_)
                    if encoder is not None and hasattr(encoder, "classes_")
                    else list(getattr(model, "classes_", range(len(probs))))
                )
                st.plotly_chart(
                    _format_prob_chart(labels, probs, "Class Probability Distribution"),
                    use_container_width=True,
                )
    except Exception as exc:
        st.error(f"Input or transformation mismatch during inference: {exc}")
        st.caption(
            "Models relying on categorical encoding, TF-IDF/SVD, or KMeans preprocessing "
            "require wiring those notebook pipeline steps into this handler."
        )


def render_project_detail(project: dict, on_back) -> None:
    slug = project["slug"]
    folder = project["folder"]
    project_num = str(project.get("id", "")).zfill(2)
    meta = PROJECT_DETAIL_META.get(_resolve_project_key(project), {})

    official_metric = meta.get("metric", project.get("metric", "N/A"))
    best_algorithm = meta.get("algorithm", "N/A")
    validation_score = meta.get(
        "validation_score",
        str(project["metric_value"]) if project.get("metric_value") is not None else "Pending",
    )
    summary_text = meta.get("summary", project.get("summary", ""))

    folder_encoded = quote(folder)
    github_folder_url = f"https://github.com/{GITHUB_REPO_ID}/tree/main/{folder_encoded}"
    hf_folder_url = f"https://huggingface.co/{HF_REPO_ID}/tree/main/{folder_encoded}"
    files_dict = project.get("hf_files", {})
    files_items = tuple(sorted(files_dict.items()))

    col_back, _, col_clear = st.columns([3.0, 5.2, 1.8])
    with col_back:
        st.button("← Back to 4TH QUBE Showcase", on_click=on_back, key="btn_back_home")
    with col_clear:
        if st.button("Clear Cache", key="btn_clear_cache"):
            load_project_bundle.clear()
            st.session_state.pop(f"loaded_{slug}", None)
            st.toast("Model cache cleared.")

    st.markdown(
        f"""
        <div class="q-detail-card">
            <div class="q-eyebrow">{html.escape(project['domain'].upper())} &bull; PROJECT #{html.escape(project_num)}</div>
            <h1 class="q-detail-title">{html.escape(project['title'])}</h1>
            <p style="color:#94A3B8; font-size:1rem; max-width:780px; margin:0;">
                {html.escape(summary_text)}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(
            f'<div class="q-kpi-box"><div class="q-kpi-label">OFFICIAL METRIC</div><div class="q-kpi-val">{html.escape(official_metric)}</div></div>',
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            f'<div class="q-kpi-box"><div class="q-kpi-label">BEST ALGORITHM</div><div class="q-kpi-val">{html.escape(best_algorithm)}</div></div>',
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            f'<div class="q-kpi-box"><div class="q-kpi-label">VALIDATION SCORE</div><div class="q-kpi-val">{html.escape(validation_score)}</div></div>',
            unsafe_allow_html=True,
        )
    with k4:
        st.markdown(
            f'<div class="q-kpi-box"><div class="q-kpi-label">LICENSE</div><div class="q-kpi-val">{html.escape(LICENSE_LABEL)}</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

    tab_demo, tab_perf, tab_files, tab_arch = st.tabs([
        "Live Inference",
        "Model & Schema",
        "Hugging Face Artifacts",
        "Architecture & Sources",
    ])

    loaded_flag_key = f"loaded_{slug}"
    bundle = None

    with tab_demo:
        if not st.session_state.get(loaded_flag_key, False):
            st.info(
                f"This project has **{len(files_dict)}** model/helper artifacts defined on Hugging Face. "
                "To conserve Streamlit Cloud memory, files are downloaded only on demand."
            )
            if st.button("Load Model from Hugging Face", key=f"btn_load_{slug}"):
                st.session_state[loaded_flag_key] = True
                st.rerun()
        else:
            try:
                with st.spinner(f"Loading '{folder}' artifacts from Hugging Face Hub..."):
                    bundle = load_project_bundle(folder, files_items)
                st.success(f"Loaded: {len(bundle)} artifact(s) ready in memory cache.")

                demo_type = project["demo_type"]
                if demo_type == "text":
                    _render_nlp_demo(slug, bundle)
                elif demo_type == "vision":
                    _render_vision_demo(bundle)
                else:
                    _render_tabular_demo(project, bundle)
            except Exception as exc:
                st.error(f"Failed to load model artifact: {exc}")
                st.caption(
                    "If you encounter a `ModuleNotFoundError`, add the required package "
                    "(e.g., `catboost`, `xgboost`, `lightgbm`, `tensorflow-cpu`) "
                    "to `requirements.txt`."
                )

    with tab_perf:
        if bundle is None:
            st.write("Open the **Live Inference** tab and load the model to inspect model details and feature schema.")
        else:
            model_keys = [k for k in bundle.keys() if k.startswith("model")]
            for mk in model_keys:
                m_obj = bundle[mk]
                st.markdown(f"**`{mk}`:** `{type(m_obj).__module__}.{type(m_obj).__name__}`")
                if hasattr(m_obj, "get_params"):
                    with st.expander(f"{mk} hyperparameters"):
                        st.json({k: str(v) for k, v in m_obj.get_params().items()})
            if "features" in bundle:
                f_list = _extract_feature_names(bundle["features"])
                with st.expander(f"Feature schema ({len(f_list)} columns)"):
                    st.write(f_list)
            encoder = bundle.get("encoder")
            raw_classes = getattr(encoder, "classes_", None)
            is_regression = project.get("domain", "").lower() == "regression"
            if (not is_regression) and raw_classes is not None:
                classes = [str(c) for c in raw_classes]
            else:
                classes = []
            if classes:
                with st.expander(f"Encoder classes ({len(classes)})"):
                    st.write(classes[:100])

    with tab_files:
        file_rows = [
            {"Role": role, "File Path (Hugging Face)": f"{folder}/{fname}"}
            for role, fname in files_dict.items()
        ]
        st.dataframe(pd.DataFrame(file_rows), use_container_width=True, hide_index=True)
        st.markdown(f"[Open Hugging Face folder →]({hf_folder_url})")

    with tab_arch:
        arch_html = (
            '<ul class="q-arch-list">'
            f'<li><strong>GitHub Notebook Folder:</strong> <a href="{html.escape(github_folder_url, quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(folder)}</a></li>'
            f'<li><strong>Hugging Face Model Folder:</strong> <a href="{html.escape(hf_folder_url, quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(HF_REPO_ID)} / {html.escape(folder)}</a></li>'
            '<li><strong>GitHub Profile:</strong> <a href="https://github.com/mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">https://github.com/mustafa-can-s-tech</a></li>'
            '<li><strong>LinkedIn Profile:</strong> <a href="https://www.linkedin.com/in/mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">https://www.linkedin.com/in/mustafa-can-s-tech</a></li>'
            '<li><strong>Kaggle Profile:</strong> <a href="https://www.kaggle.com/mustafacanseyhan" target="_blank" rel="noopener noreferrer">https://www.kaggle.com/mustafacanseyhan</a></li>'
            '<li><strong>Hugging Face Profile:</strong> <a href="https://huggingface.co/mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">https://huggingface.co/mustafa-can-s-tech</a></li>'
            '<li><strong>Streamlit Profile:</strong> <a href="https://share.streamlit.io/user/mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">https://share.streamlit.io/user/mustafa-can-s-tech</a></li>'
            '<li><strong>Medium Profile:</strong> <a href="https://medium.com/@mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">https://medium.com/@mustafa-can-s-tech</a></li>'
            f'<li><strong>License:</strong> {html.escape(LICENSE_LABEL)}</li>'
            '</ul>'
        )
        st.markdown(arch_html, unsafe_allow_html=True)

    footer_html = (
        '<footer class="site-footer">'
        '<div class="footer-left">'
        '<span class="footer-sub">&copy; 2026 &middot; </span>'
        '<span class="footer-brand">4TH QUBE</span>'
        '<span class="footer-sub"> - Millennium Technologies &middot; All Rights Reserved.</span>'
        '</div>'
        '<div class="footer-links">'
        '<a href="https://github.com/mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">GitHub</a>'
        '<a href="https://www.linkedin.com/in/mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">LinkedIn</a>'
        '<a href="https://www.kaggle.com/mustafacanseyhan" target="_blank" rel="noopener noreferrer">Kaggle</a>'
        '<a href="https://huggingface.co/mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">Hugging Face</a>'
        '<a href="https://share.streamlit.io/user/mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">Streamlit</a>'
        '<a href="https://medium.com/@mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">Medium</a>'
        '</div>'
        '</footer>'
    )
    st.markdown(footer_html, unsafe_allow_html=True)

    intro_token = st.session_state.pop("pending_detail_intro", None)
    if intro_token:
        _render_detail_intro(intro_token, f"PROJECT #{project_num}")


PROJECTS, PROJECTS_BY_SLUG = load_registry()
st.markdown(f"<style>{DETAIL_CSS}</style>", unsafe_allow_html=True)

if "active_project" not in st.session_state:
    qp = st.query_params.get("project")
    if qp in PROJECTS_BY_SLUG:
        st.session_state["active_project"] = qp
        st.session_state["pending_detail_intro"] = f"{qp}:{time.time_ns()}"
    else:
        st.session_state["active_project"] = None


def _open_project(slug: str) -> None:
    if slug in PROJECTS_BY_SLUG:
        st.session_state["active_project"] = slug
        st.session_state["pending_detail_intro"] = f"{slug}:{time.time_ns()}"
        st.query_params["project"] = slug


def _go_home() -> None:
    st.session_state["active_project"] = None
    st.session_state.pop("pending_detail_intro", None)
    st.query_params.clear()


active_slug = st.session_state.get("active_project")
active_project = PROJECTS_BY_SLUG.get(active_slug)

if active_project:
    render_project_detail(active_project, on_back=_go_home)
else:
    render_showcase(PROJECTS)
    with st.container(key="_qube_nav_bridge"):
        for item in PROJECTS:
            st.button(
                f"__qube_go__:{item['slug']}",
                key=f"_go_{item['slug']}",
                on_click=_open_project,
                args=(item["slug"],),
            )
