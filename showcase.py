import base64
import json
from pathlib import Path
import streamlit.components.v1 as components

BASE_DIR = Path(__file__).resolve().parent

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet" />
<style>
  :root {
    --bg: #060A13;
    --bg-deep: #03060C;
    --surface: #0B1220;
    --border: rgba(148, 163, 184, 0.16);
    --silver: #E2E8F0;
    --muted: #94A3B8;
    --blue: #38BDF8;
    --blue-core: #2563EB;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }

  html, body {
    width: 100%;
    height: 100%;
    overflow: hidden;
    background: #FFFFFF;
    color: var(--silver);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    -webkit-font-smoothing: antialiased;
  }

  #scroll-root {
    position: relative;
    width: 100%;
    height: 100vh;
    overflow-y: auto;
    overflow-x: hidden;
    background: #FFFFFF;
    scroll-behavior: smooth;
  }

  #scroll-root::-webkit-scrollbar { width: 8px; }
  #scroll-root::-webkit-scrollbar-track { background: #04070D; }
  #scroll-root::-webkit-scrollbar-thumb {
    background: rgba(148, 163, 184, 0.28);
    border-radius: 999px;
  }
  #scroll-root::-webkit-scrollbar-thumb:hover { background: rgba(56, 189, 248, 0.55); }

  /* 1. LUSION PRELOADER */
  #preloader {
    position: fixed;
    inset: 0;
    z-index: 9999;
    background: #02050B;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    transition: opacity 0.65s cubic-bezier(0.22, 1, 0.36, 1);
  }
  #preloader.hidden { opacity: 0; pointer-events: none; visibility: hidden; }

  .preloader-center {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 24px;
    will-change: transform, opacity, filter;
    transition: transform 0.95s cubic-bezier(0.7, 0, 0.2, 1),
                opacity 0.72s ease,
                filter 0.95s ease;
  }
  #preloader.zoom-out .preloader-center {
    transform: scale(15);
    opacity: 0;
    filter: blur(5px);
  }

  .preloader-logo-box {
    width: 124px;
    height: 124px;
    display: flex;
    align-items: center;
    justify-content: center;
    filter: drop-shadow(0 0 28px rgba(56, 189, 248, 0.38));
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
    transition: width 0.08s linear;
  }

  .preloader-brand-corner {
    position: absolute;
    left: clamp(24px, 4vw, 56px);
    bottom: clamp(18px, 3vw, 38px);
    display: flex;
    align-items: baseline;
    gap: clamp(12px, 2vw, 28px);
    color: #FFFFFF;
    font-family: 'Space Grotesk', sans-serif;
    user-select: none;
    transition: transform 0.55s ease, opacity 0.45s ease;
  }
  #preloader.zoom-out .preloader-brand-corner {
    transform: translateY(28px);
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

  /* 2. PHOTON + WAVE CURSOR TRAIL */
  #quantum-trail {
    position: fixed;
    inset: 0;
    width: 100vw;
    height: 100vh;
    pointer-events: none;
    z-index: 900;
  }

  /* 3. LINEAR WHITE TOP ANNOUNCEMENT BAR */
  #top-announcement-wrap {
    position: sticky;
    top: 0;
    z-index: 600;
    background: #FFFFFF;
    overflow: hidden;
    height: 44px;
    transition: background-color 0.25s ease;
  }
#top-announcement {
    max-width: 1440px;
    height: 44px;
    margin: 0 auto;
    padding: 0 clamp(18px, 3.5vw, 44px);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    font-size: 0.84rem;
    color: #0B1120;
    will-change: transform, opacity;
  }
  .ann-left {
    display: flex;
    align-items: center;
    gap: 8px;
    min-width: 0;
    white-space: nowrap;
    overflow: hidden;
  }
  .ann-brand {
    color: #000000;
    font-weight: 700;
    letter-spacing: -0.01em;
    flex-shrink: 0;
  }
  .ann-muted {
    color: #475569;
    font-weight: 400;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .ann-status-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 4px 12px;
    border-radius: 999px;
    background: #ECFDF5;
    border: 1px solid rgba(16, 185, 129, 0.34);
    color: #065F46;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: -0.005em;
    text-decoration: none;
    white-space: nowrap;
    flex-shrink: 0;
    transition: background-color 0.2s ease, border-color 0.2s ease, color 0.2s ease, transform 0.2s ease;
  }
  .ann-status-badge:hover {
    background: #D1FAE5;
    border-color: #10B981;
    color: #064E3B;
    transform: translateY(-1px);
  }
  .ann-pulse-dot {
    position: relative;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #10B981;
    flex-shrink: 0;
  }
  .ann-pulse-dot::after {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: 50%;
    background: #10B981;
    animation: annPulseRing 1.9s cubic-bezier(0.24, 0, 0.38, 1) infinite;
  }
  @keyframes annPulseRing {
    0% { transform: scale(1); opacity: 0.75; }
    70%, 100% { transform: scale(2.6); opacity: 0; }
  }

  #shell-frame {
    padding: 0 12px;
    background: #FFFFFF;
    will-change: padding, background-color;
  }
#shell-surface {
    background:
      radial-gradient(1080px 680px at 74% 38%, rgba(29, 78, 216, 0.14), rgba(14, 24, 48, 0.08) 42%, transparent 72%),
      radial-gradient(620px 420px at 14% 8%, rgba(148, 163, 184, 0.07), transparent 55%),
      var(--bg);
    border-top-left-radius: 22px;
    border-top-right-radius: 22px;
    min-height: 100vh;
    position: relative;
    overflow-x: clip;
    will-change: border-radius;
  }

  #navbar {
    position: sticky;
    top: 0;
    z-index: 500;
    height: 64px;
    display: flex;
    align-items: center;
    border-bottom: 1px solid transparent;
    transition: background-color 0.28s ease, border-color 0.28s ease, backdrop-filter 0.28s ease;
  }
  #navbar.docked {
    background: rgba(6, 10, 19, 0.88);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border-bottom-color: rgba(148, 163, 184, 0.16);
  }
  .nav-inner {
    width: 100%;
    max-width: 1320px;
    margin: 0 auto;
    padding: 0 clamp(20px, 3.5vw, 48px);
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .brand-link {
    display: flex;
    align-items: center;
    gap: 12px;
    text-decoration: none;
    color: #F8FAFC;
    cursor: pointer;
  }
  .brand-mini {
    width: 30px;
    height: 30px;
    object-fit: contain;
    border-radius: 6px;
  }
  .brand-wordmark {
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 0.96rem;
    letter-spacing: 0.08em;
    color: #F8FAFC;
  }
  .brand-sub {
    display: block;
    font-size: 0.56rem;
    letter-spacing: 0.22em;
    color: #94A3B8;
    font-weight: 500;
  }
  .nav-links {
    display: flex;
    align-items: center;
    gap: clamp(14px, 2.2vw, 30px);
  }
  .nav-links a {
    font-size: 0.84rem;
    color: #CBD5E1;
    text-decoration: none;
    transition: color 0.2s ease;
    cursor: pointer;
  }
  .nav-links a:hover { color: #FFFFFF; }
  .nav-actions { display: flex; align-items: center; gap: 10px; }
  .btn-ghost {
    padding: 7px 14px;
    border-radius: 999px;
    border: 1px solid rgba(148, 163, 184, 0.24);
    background: rgba(15, 23, 42, 0.5);
    color: #E2E8F0;
    font-size: 0.78rem;
    font-weight: 500;
    cursor: pointer;
    text-decoration: none;
    transition: border-color 0.2s ease, background 0.2s ease;
  }
  .btn-ghost:hover { border-color: #38BDF8; background: rgba(56, 189, 248, 0.12); color: #FFF; }
  .btn-solid {
    padding: 8px 16px;
    border-radius: 999px;
    border: 1px solid #F8FAFC;
    background: #F8FAFC;
    color: #060A13;
    font-size: 0.8rem;
    font-weight: 600;
    cursor: pointer;
    text-decoration: none;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
  }
  .btn-solid:hover {
    transform: translateY(-1px);
    box-shadow: 0 8px 24px rgba(248, 250, 252, 0.22);
  }

/* 4. RESEND HERO + FRAMELESS 4D TESSERACT */
  .hero-section {
    max-width: 1360px;
    margin: 0 auto;
    padding: clamp(14px, 2.4vh, 30px) clamp(20px, 3.5vw, 48px) clamp(18px, 3vh, 34px);
    display: grid;
    grid-template-columns: minmax(0, 1.02fr) minmax(0, 0.98fr);
    align-items: center;
    gap: clamp(18px, 3vw, 44px);
    min-height: calc(100vh - 108px);
    overflow: visible;
    position: relative;
  }
  .hero-section > div:first-child {
    position: relative;
    z-index: 3;
  }
  .hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 5px 14px;
    border-radius: 999px;
    border: 1px solid rgba(56, 189, 248, 0.28);
    background: rgba(56, 189, 248, 0.08);
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #BAE6FD;
    margin-bottom: clamp(14px, 2.2vh, 22px);
  }
  .hero-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #38BDF8;
    box-shadow: 0 0 12px #38BDF8;
  }
  .hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(2.55rem, 5.1vw, 4.65rem);
    font-weight: 600;
    line-height: 1.02;
    letter-spacing: -0.04em;
    color: #F8FAFC;
    margin-bottom: clamp(14px, 2.2vh, 20px);
  }
.hero-title span {
    display: inline-block;
    background: linear-gradient(90deg, #38BDF8 0%, #60A5FA 50%, #93C5FD 100%);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    color: transparent;
  }
  .btn-github {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
  }
  .btn-github svg {
    display: block;
    flex-shrink: 0;
  }
  .hero-desc {
    font-size: clamp(0.94rem, 1.15vw, 1.06rem);
    line-height: 1.6;
    color: #94A3B8;
    max-width: 510px;
    margin-bottom: clamp(20px, 3vh, 30px);
  }
  .hero-cta-row {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 14px;
    margin-bottom: clamp(22px, 3.6vh, 36px);
  }
  .hero-kpis {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 14px;
    padding-top: clamp(16px, 2.4vh, 24px);
    border-top: 1px solid rgba(148, 163, 184, 0.14);
  }
  .kpi-num {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.32rem;
    font-weight: 600;
    color: #F8FAFC;
  }
  .kpi-lbl {
    font-size: 0.68rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #64748B;
    margin-top: 4px;
  }

  /* Tamamen cercevesiz, seffaf ve serbest suzulen 3D/4D alan */
  .tesseract-stage {
    position: relative;
    width: 100%;
    height: min(74vh, 620px);
    background: transparent !important;
    border: none !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    outline: none !important;
    overflow: visible !important;
    pointer-events: none;
    z-index: 2;
  }
  /* Canvas stage disina gorunmez tasma payi alir -> hicbir kose veya isik kesilmez */
  #tesseract-canvas {
    position: absolute;
    left: -22%;
    top: -22%;
    width: 144%;
    height: 144%;
    display: block;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    outline: none !important;
    pointer-events: none;
  }

  /* 5. LUSION FEATURED WORK (2 x 10 GRID) */
  #featured-work {
    max-width: 1320px;
    margin: 0 auto;
    padding: clamp(56px, 7vw, 96px) clamp(20px, 3.5vw, 48px) 100px;
    border-top: 1px solid rgba(148, 163, 184, 0.12);
  }
  .fw-header {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 32px;
    margin-bottom: 36px;
    flex-wrap: wrap;
  }
  .fw-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(2.4rem, 5.2vw, 4.4rem);
    font-weight: 500;
    letter-spacing: -0.04em;
    color: #F8FAFC;
    line-height: 0.98;
  }
  .fw-meta {
    max-width: 340px;
    font-size: 0.76rem;
    line-height: 1.65;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #94A3B8;
  }

  .filter-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 42px;
  }
  .filter-pill {
    padding: 8px 16px;
    border-radius: 999px;
    border: 1px solid rgba(148, 163, 184, 0.2);
    background: rgba(12, 19, 34, 0.65);
    color: #CBD5E1;
    font-size: 0.78rem;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.22s ease;
  }
  .filter-pill:hover { border-color: rgba(56, 189, 248, 0.55); color: #FFFFFF; }
  .filter-pill.active {
    background: #F8FAFC;
    color: #060A13;
    border-color: #F8FAFC;
    font-weight: 600;
  }

  .work-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: clamp(22px, 2.8vw, 38px);
    perspective: 2500px;
  }

  .project-card {
    position: relative;
    border-radius: 24px;
    background: #0A101E;
    border: 1px solid rgba(148, 163, 184, 0.16);
    overflow: hidden;
    cursor: pointer;
    backface-visibility: hidden;
    transform: perspective(2500px) rotateX(0deg) rotateY(0deg) scale(1.0);
    transition: transform 0.45s cubic-bezier(0.22, 1, 0.36, 1),
                border-color 0.35s ease,
                box-shadow 0.35s ease;
    will-change: transform;
  }
  .project-card.is-tilting {
    transition: transform 0.14s cubic-bezier(0.22, 1, 0.36, 1),
                border-color 0.28s ease,
                box-shadow 0.28s ease;
  }
  .project-card:hover {
    border-color: rgba(56, 189, 248, 0.52);
    box-shadow: 0 26px 60px rgba(2, 6, 23, 0.72), 0 0 36px rgba(56, 189, 248, 0.10);
  }

  /* Blur-to-Sharp mikro odak gecisi (~205ms) */
  @keyframes lusionFocusSnap {
    0%   { filter: blur(3px) brightness(1.06); }
    100% { filter: blur(0px) brightness(1); }
  }

  .card-visual {
    position: relative;
    width: 100%;
    aspect-ratio: 16 / 10;
    overflow: hidden;
    background: #050A15;
  }
  .card-visual img.cover-img,
  .card-art-svg {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    transform: translate3d(0, 0, 0) scale(1);
    transform-origin: center center;
    transition: transform 0.45s cubic-bezier(0.22, 1, 0.36, 1);
    will-change: transform, filter;
  }
  .card-visual img.cover-img {
    object-fit: cover;
  }
  /* Ic SVG katmani fare hareketine zit yonde 6px-7px yumusak paralaks kaymasi yapar */
  .project-card:hover .card-art-svg {
    transform: translate3d(calc(var(--px, 0) * -7px), calc(var(--py, 0) * -6px), 0) scale(1.0);
    animation: lusionFocusSnap 0.205s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }
  .project-card:hover .card-visual img.cover-img {
    transform: translate3d(0, 0, 0) scale(1.0);
    animation: lusionFocusSnap 0.205s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }

  /* Alt katmanlarda cok ince derinlik farki (toplam kayma en fazla 7px-8px) */
  .card-art-svg .sc-bg,
  .card-art-svg .sc-mid,
  .card-art-svg .sc-fg {
    transition: transform 0.45s cubic-bezier(0.22, 1, 0.36, 1);
  }
  .card-art-svg .sc-bg {
    transform: translate3d(0, 0, 0);
  }
  .card-art-svg .sc-mid {
    transform: translate3d(calc(var(--px, 0) * -0.5px), calc(var(--py, 0) * -0.5px), 0);
  }
  .card-art-svg .sc-fg {
    transform: translate3d(calc(var(--px, 0) * -1px), calc(var(--py, 0) * -1px), 0);
  }

  /* Fare takipli buz mavisi / beyaz spotlight yansimasi */
  .card-sheen {
    position: absolute;
    inset: 0;
    pointer-events: none;
    background: radial-gradient(
      360px circle at var(--mx, 50%) var(--my, 50%),
      rgba(224, 242, 254, 0.14),
      rgba(56, 189, 248, 0.08) 34%,
      transparent 66%
    );
    opacity: 0;
    transition: opacity 0.28s ease;
    z-index: 3;
  }
  .project-card:hover .card-sheen { opacity: 1; }

  .card-top-meta {
    position: absolute;
    top: 16px;
    left: 18px;
    right: 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    z-index: 4;
    transform: translate3d(calc(var(--px, 0) * -2px), calc(var(--py, 0) * -1.5px), 0);
    transition: transform 0.45s cubic-bezier(0.22, 1, 0.36, 1);
  }
  
  .card-idx {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.72rem;
    letter-spacing: 0.16em;
    color: rgba(226, 232, 240, 0.88);
    padding: 5px 10px;
    border-radius: 999px;
    background: rgba(6, 10, 19, 0.68);
    backdrop-filter: blur(8px);
    border: 1px solid rgba(148, 163, 184, 0.24);
  }
  .card-metric {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    color: #BAE6FD;
    padding: 5px 12px;
    border-radius: 999px;
    background: rgba(6, 10, 19, 0.74);
    backdrop-filter: blur(8px);
    border: 1px solid rgba(56, 189, 248, 0.34);
  }

  .card-body {
    padding: 20px 22px 22px;
    display: flex;
    flex-direction: column;
    gap: 10px;
    background: linear-gradient(180deg, rgba(10, 16, 30, 0.94), rgba(6, 10, 19, 0.99));
  }
  .card-domain {
    font-size: 0.7rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #60A5FA;
    font-weight: 600;
  }

  /* Lusion tarzı soldan kayan "→" baslik oku animasyonu */
  .card-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(1.08rem, 1.45vw, 1.32rem);
    font-weight: 600;
    letter-spacing: -0.02em;
    color: #F8FAFC;
    line-height: 1.25;
    display: flex;
    align-items: flex-start;
    overflow: hidden;
  }
  .card-title .title-arrow {
    display: inline-block;
    width: 0;
    margin-right: 0;
    opacity: 0;
    transform: translateX(-16px);
    color: #38BDF8;
    flex-shrink: 0;
    transition: width 0.28s cubic-bezier(0.22, 1, 0.36, 1),
                margin-right 0.28s cubic-bezier(0.22, 1, 0.36, 1),
                opacity 0.2s ease,
                transform 0.28s cubic-bezier(0.22, 1, 0.36, 1);
  }
  .card-title .title-text {
    display: inline-block;
    transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1), color 0.22s ease;
  }
  .project-card:hover .card-title .title-arrow {
    width: 1.05em;
    margin-right: 8px;
    opacity: 1;
    transform: translateX(0);
  }
  .project-card:hover .card-title .title-text {
    color: #FFFFFF;
    transform: translateX(2px);
  }

  .card-summary {
    font-size: 0.86rem;
    line-height: 1.5;
    color: #94A3B8;
  }
  .card-foot {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 8px;
    padding-top: 12px;
    border-top: 1px solid rgba(148, 163, 184, 0.12);
    font-size: 0.8rem;
  }
  .card-score { color: #CBD5E1; font-variant-numeric: tabular-nums; }
  .card-cta {
    color: #F8FAFC;
    font-weight: 600;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), color 0.2s ease;
  }
  .project-card:hover .card-cta { transform: translateX(4px); color: #38BDF8; }

  footer.site-footer {
    max-width: 1320px;
    margin: 0 auto;
    padding: 36px clamp(20px, 3.5vw, 48px) 48px;
    border-top: 1px solid rgba(148, 163, 184, 0.14);
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 16px;
    font-size: 0.8rem;
    color: #64748B;
  }
  .footer-links { display: flex; flex-wrap: wrap; gap: 20px; }
  .footer-links a {
    color: #94A3B8;
    text-decoration: none;
    transition: color 0.2s ease, text-shadow 0.2s ease;
  }
  .footer-links a:hover {
    color: #FFFFFF;
    text-shadow: 0 0 12px rgba(255, 255, 255, 0.45);
  }

@media (max-width: 960px) {
    .hero-section { grid-template-columns: 1fr; text-align: left; min-height: auto; padding-top: 28px; }
    .tesseract-stage { height: min(56vw, 380px); margin-top: 12px; }
    #tesseract-canvas { left: -12%; top: -12%; width: 124%; height: 124%; }
    .work-grid { grid-template-columns: 1fr; }
    .nav-links { display: none; }
    .ann-muted { display: none; }
    .hero-kpis { grid-template-columns: repeat(2, 1fr); }
  }
</style>
</head>
<body>

  <div id="preloader" aria-label="4TH QUBE Opening">
    <div class="preloader-center">
      <div class="preloader-logo-box" id="preloader-logo"></div>
      <div class="preloader-bar-track">
        <div class="preloader-bar-fill" id="preloader-bar"></div>
      </div>
    </div>
    <div class="preloader-brand-corner">
      <div class="preloader-brand-text">4TH QUBE</div>
      <div class="preloader-pct" id="preloader-pct">00</div>
    </div>
  </div>

  <canvas id="quantum-trail"></canvas>

  <div id="scroll-root">

    <div id="top-announcement-wrap">
      <div id="top-announcement">
        <div class="ann-left">
          <span class="ann-brand">4TH QUBE Become A Pro</span>
          <span class="ann-muted">&mdash; Production-Grade AI Architecture &amp; 20 End-to-End Machine Learning Pipelines.</span>
        </div>
        <a class="ann-status-badge" href="https://huggingface.co/mustafa-can-s-tech/4th-qube-become-a-pro" target="_blank" rel="noopener noreferrer">
          <span class="ann-pulse-dot" aria-hidden="true"></span>
          <span>20 Models Active on Hugging Face</span>
        </a>
      </div>
    </div>

    <div id="shell-frame">
      <div id="shell-surface">

<nav id="navbar">
          <div class="nav-inner">
            <a class="brand-link" id="nav-top-btn">
              <span id="nav-logo-slot"></span>
              <span>
                <span class="brand-wordmark">4TH QUBE</span>
                <span class="brand-sub">MILLENNIUM TECHNOLOGIES</span>
              </span>
            </a>

            <div class="nav-links">
              <a data-scroll="featured-work">Solutions</a>
              <a data-filter="Tabular Classification">Tabular</a>
              <a data-filter="Regression">Regression</a>
              <a data-filter="Natural Language Processing">NLP</a>
              <a data-filter="Time Series Forecasting">Time Series</a>
              <a data-filter="Computer Vision">Computer Vision</a>
            </div>

            <div class="nav-actions">
              <button class="btn-ghost" id="replay-intro" type="button">↺ Intro</button>
              <a class="btn-solid" id="nav-explore-btn">Explore 20 Projects</a>
            </div>
          </div>
        </nav>

        <section class="hero-section" id="hero">
          <div>
            <div class="hero-badge">
              <span class="hero-dot"></span>
              <span>Applied AI &amp; Data Science Hub</span>
            </div>
            <h1 class="hero-title">
              20 Live Artificial <span>Intelligence</span><br />
              Solutions. One Hub.
            </h1>
            <p class="hero-desc">
              20 leak-free, reproducible end-to-end machine learning pipelines across
              classification, natural language processing, computer vision, regression,
              and time series forecasting. Live experience in a single enterprise showcase.
            </p>
            <div class="hero-cta-row">
              <a class="btn-solid" id="hero-cta-work">Featured Work &rarr;</a>
              <a class="btn-ghost btn-github" href="https://github.com/mustafa-can-s-tech" target="_blank" rel="noopener">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true">
                  <path d="M8 0c4.42 0 8 3.58 8 8a8.013 8.013 0 0 1-5.45 7.59c-.4.08-.55-.17-.55-.38 0-.27.01-1.13.01-2.2 0-.75-.25-1.23-.54-1.48 1.78-.2 3.65-.88 3.65-3.95 0-.88-.31-1.59-.82-2.15.08-.2.36-1.02-.08-2.12 0 0-.67-.22-2.2.82-.64-.18-1.32-.27-2-.27-.68 0-1.36.09-2 .27-1.53-1.03-2.2-.82-2.2-.82-.44 1.1-.16 1.92-.08 2.12-.51.56-.82 1.28-.82 2.15 0 3.06 1.86 3.75 3.64 3.95-.23.2-.44.55-.51 1.07-.46.21-1.61.55-2.33-.66-.15-.24-.6-.83-1.23-.82-.67.01-.27.38.01.53.34.19.73.9.82 1.13.16.45.68 1.31 2.69.94 0 .67.01 1.3.01 1.49 0 .21-.15.45-.55.38A7.995 7.995 0 0 1 0 8c0-4.42 3.58-8 8-8Z"/>
                </svg>
                <span>GitHub Portfolio</span>
              </a>
            </div>
            <div class="hero-kpis">
              <div><div class="kpi-num">20</div><div class="kpi-lbl">ML PIPELINES</div></div>
              <div><div class="kpi-num">05</div><div class="kpi-lbl">SOLUTION DOMAINS</div></div>
              <div><div class="kpi-num">4D</div><div class="kpi-lbl">TESSERACT ENGINE</div></div>
              <div><div class="kpi-num">CC 4.0</div><div class="kpi-lbl">BY-NC-ND LICENSE</div></div>
            </div>
          </div>

          <div class="tesseract-stage" aria-label="4D Tesseract Animation">
            <canvas id="tesseract-canvas"></canvas>
          </div>
        </section>

        <section id="featured-work">
          <div class="fw-header">
            <h2 class="fw-title">Featured Work</h2>
            <p class="fw-meta">
              20 PROJECTS DEVELOPED ACROSS 5 CORE DOMAINS OF DATA SCIENCE AND MACHINE LEARNING,
              EACH STRUCTURED FOR LIVE CASE ANALYSIS AND INTERACTIVE MODEL INFERENCE.
            </p>
          </div>

          <div class="filter-bar" id="filter-bar"></div>
          <div class="work-grid" id="work-grid"></div>
        </section>

        <footer class="site-footer">
          <div class="footer-left">
            &copy; 2026 &middot; <strong style="color:#F8FAFC; font-family:'Space Grotesk', sans-serif; font-weight:600; letter-spacing:-0.01em;">4TH QUBE</strong> - Millennium Technologies &middot; All Rights Reserved.
          </div>
          <div class="footer-links">
            <a href="https://github.com/mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">GitHub</a>
            <a href="https://www.linkedin.com/in/mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">LinkedIn</a>
            <a href="https://www.kaggle.com/mustafacanseyhan" target="_blank" rel="noopener noreferrer">Kaggle</a>
            <a href="https://huggingface.co/mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">Hugging Face</a>
            <a href="https://share.streamlit.io/user/mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">Streamlit</a>
            <a href="https://medium.com/@mustafa-can-s-tech" target="_blank" rel="noopener noreferrer">Medium</a>
          </div>
        </footer>

      </div>
    </div>
  </div>

<script>
(function () {
  "use strict";

  const PROJECTS = __PROJECTS_JSON__;
  const LOGO_PATH = "__LOGO_URL__";

  try {
    const fe = window.frameElement;
    if (fe) {
      Object.assign(fe.style, {
        position: "fixed",
        inset: "0",
        width: "100vw",
        height: "100vh",
        border: "none",
        zIndex: "99990",
        background: "#060A13"
      });
    }
  } catch (e) {}

  function buildLogoSVG(size) {
    return (
      '<svg viewBox="0 0 120 120" width="' + size + '" height="' + size + '" xmlns="http://www.w3.org/2000/svg">' +
      '<defs>' +
      '<linearGradient id="qSilver" x1="0%" y1="0%" x2="100%" y2="100%">' +
      '<stop offset="0%" stop-color="#FFFFFF"/><stop offset="48%" stop-color="#CBD5E1"/><stop offset="100%" stop-color="#64748B"/>' +
      '</linearGradient>' +
      '<linearGradient id="qBlue" x1="0%" y1="0%" x2="100%" y2="100%">' +
      '<stop offset="0%" stop-color="#93C5FD"/><stop offset="55%" stop-color="#2563EB"/><stop offset="100%" stop-color="#0EA5E9"/>' +
      '</linearGradient>' +
      '</defs>' +
      '<polygon points="60,12 100,35 100,82 60,105 20,82 20,35" fill="none" stroke="url(#qSilver)" stroke-width="6.5" stroke-linejoin="round"/>' +
      '<polyline points="20,35 60,58 100,35" fill="none" stroke="url(#qSilver)" stroke-width="4.5" stroke-linejoin="round"/>' +
      '<line x1="60" y1="58" x2="60" y2="105" stroke="url(#qSilver)" stroke-width="4.5"/>' +
      '<polygon points="60,30 82,43 82,70 60,83 38,70 38,43" fill="none" stroke="url(#qBlue)" stroke-width="3.6" stroke-linejoin="round"/>' +
      '<line x1="60" y1="12" x2="60" y2="30" stroke="url(#qBlue)" stroke-width="2.6"/>' +
      '<line x1="100" y1="35" x2="82" y2="43" stroke="url(#qBlue)" stroke-width="2.6"/>' +
      '<line x1="20" y1="35" x2="38" y2="43" stroke="url(#qBlue)" stroke-width="2.6"/>' +
      '<line x1="100" y1="82" x2="82" y2="70" stroke="url(#qBlue)" stroke-width="2.6"/>' +
      '<line x1="20" y1="82" x2="38" y2="70" stroke="url(#qBlue)" stroke-width="2.6"/>' +
      '<line x1="60" y1="105" x2="60" y2="83" stroke="url(#qBlue)" stroke-width="2.6"/>' +
      '<path d="M 68 82 C 84 82, 92 98, 110 100 C 96 108, 76 102, 66 90 Z" fill="url(#qSilver)"/>' +
      '</svg>'
    );
  }

  function injectLogo(el, size, imgClass) {
    if (!LOGO_PATH) {
      el.innerHTML = buildLogoSVG(size);
      return;
    }
    const img = document.createElement("img");
    img.src = LOGO_PATH;
    img.alt = "4TH QUBE";
    if (imgClass) img.className = imgClass;
    img.onerror = function () { el.innerHTML = buildLogoSVG(size); };
    el.innerHTML = "";
    el.appendChild(img);
  }

  injectLogo(document.getElementById("preloader-logo"), 118, "");
  injectLogo(document.getElementById("nav-logo-slot"), 30, "brand-mini");

  /* 1. Preloader */
  const preloader = document.getElementById("preloader");
  const barEl = document.getElementById("preloader-bar");
  const pctEl = document.getElementById("preloader-pct");

  function runPreloader() {
    preloader.classList.remove("hidden", "zoom-out");
    barEl.style.width = "0%";
    pctEl.textContent = "00";
    const start = performance.now();
    const duration = 1550;

    function tick(now) {
      const t = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - t, 3);
      const pct = Math.round(eased * 100);
      barEl.style.width = pct + "%";
      pctEl.textContent = String(pct).padStart(2, "0");

      if (t < 1) {
        requestAnimationFrame(tick);
      } else {
        setTimeout(function () {
          preloader.classList.add("zoom-out");
          try { sessionStorage.setItem("qube_intro_done", "1"); } catch (e) {}
          setTimeout(function () { preloader.classList.add("hidden"); }, 820);
        }, 140);
      }
    }
    requestAnimationFrame(tick);
  }

  let introAlreadyPlayed = false;
  try { introAlreadyPlayed = sessionStorage.getItem("qube_intro_done") === "1"; } catch (e) {}
  if (introAlreadyPlayed) {
    preloader.classList.add("hidden");
  } else {
    runPreloader();
  }
  document.getElementById("replay-intro").addEventListener("click", runPreloader);

  /* 2. Scroll morph */
  const scrollRoot = document.getElementById("scroll-root");
  const annWrap = document.getElementById("top-announcement-wrap");
  const annInner = document.getElementById("top-announcement");
  const shellFrame = document.getElementById("shell-frame");
  const shellSurface = document.getElementById("shell-surface");
  const navbar = document.getElementById("navbar");

  function updateScrollMorph() {
    const y = scrollRoot.scrollTop;
    const p = Math.max(0, Math.min(1, y / 120));

    annWrap.style.height = (44 * (1 - p)).toFixed(2) + "px";
    annInner.style.opacity = String((1 - p * 1.4).toFixed(3));
    annInner.style.transform = "translateY(" + (-12 * p).toFixed(1) + "px)";

    const pad = (12 * (1 - p)).toFixed(2);
    shellFrame.style.paddingLeft = pad + "px";
    shellFrame.style.paddingRight = pad + "px";

    const radius = (22 * (1 - p)).toFixed(2) + "px";
    shellSurface.style.borderTopLeftRadius = radius;
    shellSurface.style.borderTopRightRadius = radius;

    if (p > 0.45) {
      annWrap.style.backgroundColor = "#060A13";
      shellFrame.style.backgroundColor = "#060A13";
      navbar.classList.add("docked");
    } else {
      annWrap.style.backgroundColor = "#FFFFFF";
      shellFrame.style.backgroundColor = "#FFFFFF";
      navbar.classList.remove("docked");
    }
  }
  scrollRoot.addEventListener("scroll", updateScrollMorph, { passive: true });
  updateScrollMorph();

  function scrollToEl(id) {
    const target = document.getElementById(id);
    if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  document.getElementById("nav-explore-btn").addEventListener("click", function () { scrollToEl("featured-work"); });
  document.getElementById("hero-cta-work").addEventListener("click", function () { scrollToEl("featured-work"); });
  document.getElementById("nav-top-btn").addEventListener("click", function () { scrollRoot.scrollTo({ top: 0, behavior: "smooth" }); });

  /* 3. Gizli Streamlit buton koprusu (O(1) guvenilir gecis) */
  function openProject(slug) {
    try {
      const parentDoc = window.parent.document;
      const byKey = parentDoc.querySelector(".st-key-_go_" + slug + " button");
      if (byKey) {
        byKey.click();
        return;
      }

      const targetLabel = "__qube_go__:" + slug;
      const allButtons = parentDoc.querySelectorAll("button");
      for (let i = 0; i < allButtons.length; i++) {
        if ((allButtons[i].textContent || "").trim() === targetLabel) {
          allButtons[i].click();
          return;
        }
      }
    } catch (e) {}

    try {
      const baseUrl = window.parent.location.origin + window.parent.location.pathname;
      window.open(baseUrl + "?project=" + encodeURIComponent(slug), "_blank", "noopener");
      return;
    } catch (e) {}

    if (document.referrer) {
      try {
        const ref = new URL(document.referrer);
        ref.searchParams.set("project", slug);
        window.open(ref.toString(), "_blank", "noopener");
      } catch (e) {}
    }
  }

  /* 4. Escape helper + kapak uretici */
  function esc(str) {
    return String(str).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

const ID_TO_SCENE_KEY = {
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
    "20": "store_sales"
  };

  function resolveSceneKey(p) {
    const s = (String(p.slug || "") + " " + String(p.title || "") + " " + String(p.folder || "")).toLowerCase();
    if (s.indexOf("spaceship") !== -1) return "spaceship";
    if (s.indexOf("titanic") !== -1) return "titanic";
    if (s.indexOf("apr") !== -1 && (s.indexOf("2021") !== -1 || s.indexOf("tps") !== -1 || s.indexOf("tabular") !== -1)) return "tps_apr_2021";
    if (s.indexOf("forest") !== -1 || s.indexOf("cover type") !== -1) return "forest_cover";
    if (s.indexOf("leaf") !== -1) return "leaf";
    if (s.indexOf("overfit") !== -1) return "dont_overfit";
    if (s.indexOf("mar") !== -1 && (s.indexOf("2021") !== -1 || s.indexOf("tps") !== -1 || s.indexOf("tabular") !== -1)) return "tps_mar_2021";
    if (s.indexOf("francisco") !== -1 || s.indexOf("sf-crime") !== -1 || s.indexOf("crime") !== -1) return "sf_crime";
    if (s.indexOf("otto") !== -1) return "otto";
    if (s.indexOf("santander") !== -1) return "santander";
    if (s.indexOf("disaster") !== -1 || s.indexOf("tweet") !== -1) return "disaster_tweets";
    if (s.indexOf("popcorn") !== -1 || s.indexOf("bag of words") !== -1 || s.indexOf("bags-of-popcorn") !== -1) return "popcorn";
    if (s.indexOf("spooky") !== -1 || s.indexOf("author") !== -1) return "spooky";
    if (s.indexOf("digit") !== -1 || s.indexOf("recognizer") !== -1 || s.indexOf("mnist") !== -1) return "digit";
    if (s.indexOf("tmdb") !== -1 || s.indexOf("box office") !== -1 || s.indexOf("box-office") !== -1) return "tmdb";
    if (s.indexOf("mercedes") !== -1 || s.indexOf("greener") !== -1) return "mercedes";
    if (s.indexOf("jan") !== -1 && (s.indexOf("2021") !== -1 || s.indexOf("tps") !== -1 || s.indexOf("tabular") !== -1)) return "tps_jan_2021";
    if (s.indexOf("taxi") !== -1 || s.indexOf("nyc") !== -1) return "nyc_taxi";
    if (s.indexOf("bike") !== -1 || s.indexOf("sharing") !== -1) return "bike_sharing";
    if (s.indexOf("store") !== -1 || s.indexOf("sales") !== -1) return "store_sales";
    const padded = String(p.id || "").padStart(2, "0");
    return ID_TO_SCENE_KEY[padded] || "tps_apr_2021";
  }

  function svgGlowPath(d, color, coreW, haloW, dash) {
    const dashAttr = dash ? ' stroke-dasharray="' + dash + '"' : "";
    return (
      '<path d="' + d + '" fill="none" stroke="' + color + '" stroke-opacity="0.22" stroke-width="' + haloW + '" stroke-linecap="round" stroke-linejoin="round"' + dashAttr + '/>' +
      '<path d="' + d + '" fill="none" stroke="' + color + '" stroke-opacity="0.92" stroke-width="' + coreW + '" stroke-linecap="round" stroke-linejoin="round"' + dashAttr + '/>'
    );
  }

  function svgNode(x, y, r, color) {
    return (
      '<circle cx="' + x + '" cy="' + y + '" r="' + (r * 2.5).toFixed(1) + '" fill="' + color + '" fill-opacity="0.18"/>' +
      '<circle cx="' + x + '" cy="' + y + '" r="' + r.toFixed(1) + '" fill="#F8FAFC"/>' +
      '<circle cx="' + x + '" cy="' + y + '" r="' + (r * 1.45).toFixed(1) + '" fill="none" stroke="' + color + '" stroke-opacity="0.72" stroke-width="0.9"/>'
    );
  }

  function seeded(n) {
    const x = Math.sin(n * 127.1 + 311.7) * 43758.5453123;
    return x - Math.floor(x);
  }

  function buildUniqueScene(key, uid) {
    let extraDefs = "";
    let bg = "";
    let mid = "";
    let fg = "";

    /* 01 — Titanic: Sonar dalgalari + izometrik gemi silueti + hayatta kalma olasilik egrisi */
    if (key === "titanic") {
      bg =
        '<g stroke="#38BDF8" stroke-opacity="0.14" fill="none" stroke-width="1">' +
        '<ellipse cx="268" cy="242" rx="88" ry="26"/>' +
        '<ellipse cx="268" cy="242" rx="146" ry="44" stroke-dasharray="6 7"/>' +
        '<ellipse cx="268" cy="242" rx="208" ry="62" stroke-opacity="0.09"/>' +
        '<ellipse cx="268" cy="242" rx="268" ry="80" stroke-opacity="0.06"/>' +
        '</g>' +
        '<line x1="268" y1="242" x2="430" y2="195" stroke="#38BDF8" stroke-opacity="0.22" stroke-width="1"/>';

      mid =
        /* Izometrik Titanic govde */
        svgGlowPath("M126 218 L150 246 L392 182 L412 152 L392 146 L126 218 Z", "#93C5FD", 1.5, 5) +
        '<path d="M126 218 L150 246 L392 182 L412 152 L392 146 Z" fill="#0EA5E9" fill-opacity="0.08"/>' +
        /* Ust guverte katmanlari */
        svgGlowPath("M168 206 L372 151 M184 191 L356 145 M202 178 L342 140", "#E2E8F0", 1.1, 3.2) +
        /* 4 egimli baca */
        '<g fill="#0C192F" stroke="#38BDF8" stroke-width="1.2">' +
        '<polygon points="212,175 224,142 238,138 226,171"/>' +
        '<polygon points="248,165 260,132 274,128 262,161"/>' +
        '<polygon points="284,155 296,122 310,118 298,151"/>' +
        '<polygon points="320,145 332,112 346,108 334,141"/>' +
        '</g>' +
        /* Su hatti yansimasi */
        '<path d="M136 254 L398 186" stroke="#38BDF8" stroke-opacity="0.45" stroke-width="1" stroke-dasharray="4 6"/>';

      fg =
        /* Hayatta kalma sigmoid olasilik egrisi */
        svgGlowPath("M356 292 C 415 290, 440 262, 466 202 C 492 142, 518 112, 568 106", "#38BDF8", 1.8, 6) +
        '<line x1="356" y1="292" x2="568" y2="292" stroke="#94A3B8" stroke-opacity="0.22" stroke-width="1"/>' +
        '<line x1="356" y1="292" x2="356" y2="106" stroke="#94A3B8" stroke-opacity="0.22" stroke-width="1"/>' +
        svgNode(466, 202, 3.6, "#38BDF8") +
        svgNode(522, 122, 2.8, "#BAE6FD") +
        svgNode(126, 218, 2.6, "#E2E8F0") +
        '<text x="480" y="96" font-family="Space Grotesk, sans-serif" font-size="9" letter-spacing="1.6" fill="#7DD3FC" fill-opacity="0.72">P(SURVIVE)</text>';
    }

    /* 02 — Spaceship Titanic: Solucan deligi halkasi + yorungede futuristik uzay gemisi */
    else if (key === "spaceship") {
      let stars = "";
      for (let i = 0; i < 34; i++) {
        const sx = 35 + seeded(i + 1) * 550;
        const sy = 25 + seeded(i + 37) * 320;
        const sr = 0.6 + seeded(i + 71) * 1.1;
        stars += '<circle cx="' + sx.toFixed(1) + '" cy="' + sy.toFixed(1) + '" r="' + sr.toFixed(1) + '" fill="#E2E8F0" fill-opacity="' + (0.22 + seeded(i + 9) * 0.55).toFixed(2) + '"/>';
      }
      bg = stars +
        '<g stroke="#38BDF8" stroke-opacity="0.09" stroke-width="0.9">' +
        '<line x1="292" y1="194" x2="20" y2="20"/><line x1="292" y1="194" x2="600" y2="30"/>' +
        '<line x1="292" y1="194" x2="10" y2="360"/><line x1="292" y1="194" x2="600" y2="355"/>' +
        '</g>';

      let rings = "";
      for (let k = 0; k < 6; k++) {
        const rx = 44 + k * 21;
        const ry = 26 + k * 14;
        rings += '<ellipse cx="292" cy="194" rx="' + rx + '" ry="' + ry + '" fill="none" stroke="' + (k % 2 === 0 ? "#38BDF8" : "#93C5FD") + '" stroke-opacity="' + (0.72 - k * 0.09).toFixed(2) + '" stroke-width="' + (1.8 - k * 0.16).toFixed(2) + '" transform="rotate(-18 292 194)"/>';
      }
      mid =
        rings +
        '<ellipse cx="292" cy="194" rx="220" ry="74" fill="none" stroke="#E2E8F0" stroke-opacity="0.22" stroke-width="1" stroke-dasharray="5 8" transform="rotate(-18 292 194)"/>' +
        svgGlowPath("M94 252 Q 200 130 292 194 Q 385 256 484 128", "#38BDF8", 1.2, 4.5, "4 6");

      fg =
        /* Futuristik delta uzay gemisi */
        '<g transform="translate(442 132) rotate(-32)">' +
        '<path d="M-24 10 L-10 0 L28 0 L-10 -12 Z" fill="#0B162C" fill-opacity="0.9"/>' +
        svgGlowPath("M-24 8 L-10 0 L30 0 L-10 -12 Z M-10 0 L6 0", "#E2E8F0", 1.5, 4.5) +
        '<line x1="-26" y1="0" x2="-62" y2="0" stroke="#38BDF8" stroke-width="2" stroke-opacity="0.72"/>' +
        '</g>' +
        svgNode(292, 194, 4.2, "#38BDF8") +
        svgNode(152, 240, 2.5, "#BAE6FD") +
        svgNode(442, 132, 2.8, "#FFFFFF");
    }

    /* 03 — TPS Apr 2021: Karar agaci dallanma + sinir agi + hiper-duzlem cizgileri */
    else if (key === "tps_apr_2021") {
      bg =
        '<g stroke="#64748B" stroke-opacity="0.14" stroke-width="1">' +
        '<line x1="255" y1="54" x2="255" y2="334" stroke-dasharray="3 6"/>' +
        '<line x1="395" y1="54" x2="395" y2="334" stroke-dasharray="3 6"/>' +
        '</g>';

      const L1 = [[310, 108], [310, 166], [310, 224], [310, 282]];
      const L2 = [[422, 86], [422, 140], [422, 194], [422, 248], [422, 302]];
      const L3 = [[522, 146], [522, 242]];
      let net = "";
      L1.forEach(function (a, i) {
        L2.forEach(function (b, j) {
          const hot = (i + j) % 4 === 0;
          net += '<line x1="' + a[0] + '" y1="' + a[1] + '" x2="' + b[0] + '" y2="' + b[1] + '" stroke="' + (hot ? "#38BDF8" : "#94A3B8") + '" stroke-opacity="' + (hot ? "0.52" : "0.18") + '" stroke-width="' + (hot ? "1.3" : "0.8") + '"/>';
        });
      });
      L2.forEach(function (a, i) {
        L3.forEach(function (b, j) {
          net += '<line x1="' + a[0] + '" y1="' + a[1] + '" x2="' + b[0] + '" y2="' + b[1] + '" stroke="#7DD3FC" stroke-opacity="' + ((i + j) % 2 === 0 ? "0.45" : "0.2") + '" stroke-width="1"/>';
        });
      });

      mid =
        /* Karar agaci dallari */
        svgGlowPath("M86 194 L158 128 L228 96 M158 128 L228 158 M86 194 L158 260 L228 226 M158 260 L228 290", "#93C5FD", 1.3, 4) +
        net +
        /* Hiper-duzlem ayirma cizgileri */
        '<polygon points="246,320 388,68 418,76 276,328" fill="#38BDF8" fill-opacity="0.06" stroke="#38BDF8" stroke-opacity="0.4" stroke-width="1"/>';

      let nodes = svgNode(86, 194, 3.6, "#38BDF8") + svgNode(158, 128, 2.8, "#E2E8F0") + svgNode(158, 260, 2.8, "#E2E8F0");
      L1.forEach(function (p) { nodes += svgNode(p[0], p[1], 2.7, "#93C5FD"); });
      L2.forEach(function (p) { nodes += svgNode(p[0], p[1], 2.5, "#38BDF8"); });
      L3.forEach(function (p) { nodes += svgNode(p[0], p[1], 3.8, "#E2E8F0"); });
      fg = nodes + svgGlowPath("M188 312 L488 74", "#38BDF8", 1.2, 4.5, "6 5");
    }

    /* 04 — Forest Cover Type: Izometrik topografik kontur egrileri (7 katman) */
    else if (key === "forest_cover") {
      bg =
        '<g stroke="#64748B" stroke-opacity="0.14" stroke-width="0.9">' +
        '<path d="M60 280 L310 155 L560 280 L310 355 Z" fill="none"/>' +
        '<path d="M122 280 L310 185 L498 280 L310 338 Z" fill="none" stroke-dasharray="3 5"/>' +
        '</g>';

      let layers = "";
      const colors = ["#0284C7", "#0EA5E9", "#38BDF8", "#60A5FA", "#7DD3FC", "#BAE6FD", "#F1F5F9"];
      for (let i = 0; i < 7; i++) {
        const s = 1 - i * 0.115;
        const cy = 266 - i * 21;
        const rx = 205 * s;
        const ry = 66 * s;
        const d =
          "M " + (310 - rx).toFixed(1) + " " + cy +
          " C " + (310 - rx * 0.65).toFixed(1) + " " + (cy - ry * 1.15).toFixed(1) + ", " +
          (310 + rx * 0.25).toFixed(1) + " " + (cy - ry * 1.35).toFixed(1) + ", " +
          (310 + rx * 0.85).toFixed(1) + " " + (cy - ry * 0.15).toFixed(1) +
          " C " + (310 + rx * 1.12).toFixed(1) + " " + (cy + ry * 0.95).toFixed(1) + ", " +
          (310 - rx * 0.28).toFixed(1) + " " + (cy + ry * 1.15).toFixed(1) + ", " +
          (310 - rx).toFixed(1) + " " + cy + " Z";
        layers +=
          '<path d="' + d + '" fill="' + colors[i] + '" fill-opacity="' + (0.04 + i * 0.015).toFixed(3) + '" stroke="' + colors[i] + '" stroke-opacity="' + (0.45 + i * 0.08).toFixed(2) + '" stroke-width="' + (1.1 + i * 0.1).toFixed(2) + '"/>';
      }
      mid = layers;

      let legend = "";
      for (let j = 0; j < 7; j++) {
        legend += '<rect x="' + (472 + j * 11) + '" y="' + (322 - j * 4) + '" width="6" height="' + (10 + j * 4) + '" rx="2" fill="' + colors[j] + '" fill-opacity="0.78"/>';
      }
      fg =
        '<line x1="310" y1="266" x2="310" y2="118" stroke="#BAE6FD" stroke-opacity="0.45" stroke-width="1" stroke-dasharray="3 4"/>' +
        svgNode(310, 140, 3.8, "#38BDF8") +
        svgNode(232, 206, 2.5, "#7DD3FC") +
        svgNode(396, 232, 2.4, "#93C5FD") +
        legend;
    }

    /* 05 — Leaf Classification: Altin oran geometrisi + damar aglari parlayan botanik yaprak */
    else if (key === "leaf") {
      bg =
        '<g stroke="#94A3B8" stroke-opacity="0.14" fill="none" stroke-width="0.9">' +
        '<rect x="148" y="80" width="324" height="200" rx="2"/>' +
        '<rect x="272" y="80" width="200" height="200" rx="2"/>' +
        '<path d="M148 280 A 200 200 0 0 1 348 80 A 124 124 0 0 1 472 204 A 76 76 0 0 1 396 280" stroke="#38BDF8" stroke-opacity="0.22" stroke-dasharray="4 5"/>' +
        '</g>';

      mid =
        svgGlowPath("M168 292 C 180 175, 290 95, 458 96 C 436 226, 336 296, 168 292 Z", "#38BDF8", 1.7, 5.5) +
        '<path d="M168 292 C 180 175, 290 95, 458 96 C 436 226, 336 296, 168 292 Z" fill="#0EA5E9" fill-opacity="0.06"/>' +
        svgGlowPath("M168 292 C 258 232, 342 164, 458 96", "#E2E8F0", 1.6, 4.5) +
        /* Yan damar aglari */
        '<g stroke="#7DD3FC" stroke-opacity="0.62" stroke-width="1.05" fill="none">' +
        '<path d="M226 254 C 216 218, 224 190, 240 166"/>' +
        '<path d="M226 254 C 266 266, 304 260, 336 244"/>' +
        '<path d="M278 218 C 268 182, 276 154, 298 130"/>' +
        '<path d="M278 218 C 318 228, 356 218, 386 196"/>' +
        '<path d="M336 178 C 330 148, 342 126, 362 110"/>' +
        '<path d="M336 178 C 368 184, 398 172, 420 154"/>' +
        '<path d="M394 136 C 392 120, 400 108, 412 100"/>' +
        '<path d="M394 136 C 414 140, 430 132, 442 122"/>' +
        '</g>';

      fg =
        svgNode(168, 292, 2.8, "#E2E8F0") +
        svgNode(226, 254, 2.6, "#38BDF8") +
        svgNode(278, 218, 2.9, "#7DD3FC") +
        svgNode(336, 178, 2.9, "#38BDF8") +
        svgNode(394, 136, 2.5, "#BAE6FD") +
        svgNode(458, 96, 3.4, "#FFFFFF");
    }

    /* 06 — Don't Overfit! II: 300 boyutlu gurultu bulutu + temiz L1/Ridge karar siniri */
    else if (key === "dont_overfit") {
      let noise = "";
      for (let i = 0; i < 84; i++) {
        const px = 70 + seeded(i + 5) * 480;
        const py = 52 + seeded(i + 19) * 280;
        const distCurve = Math.abs(py - (265 - (px - 70) * 0.36 + Math.sin(px * 0.013) * 32));
        const near = distCurve < 34;
        noise += '<circle cx="' + px.toFixed(1) + '" cy="' + py.toFixed(1) + '" r="' + (near ? "2.1" : "1.4") + '" fill="' + (near ? "#38BDF8" : "#94A3B8") + '" fill-opacity="' + (near ? "0.52" : (0.14 + seeded(i) * 0.24).toFixed(2)) + '"/>';
      }
      bg =
        '<g stroke="#64748B" stroke-opacity="0.16" stroke-width="1">' +
        '<line x1="64" y1="194" x2="556" y2="194"/><line x1="310" y1="40" x2="310" y2="348"/>' +
        '</g>' + noise;

      mid =
        /* Overfit tirtikli hayalet cizgi (zayif kesik) */
        '<path d="M74 282 L106 168 L138 296 L172 142 L206 254 L236 118 L272 248 L306 122 L344 236 L380 102 L416 218 L452 92 L488 190 L526 78 L548 118" fill="none" stroke="#94A3B8" stroke-opacity="0.34" stroke-width="1.1" stroke-dasharray="3 4"/>' +
        /* Margin seridi */
        '<path d="M72 238 C 190 218, 250 182, 340 156 C 430 130, 485 110, 548 76" fill="none" stroke="#38BDF8" stroke-opacity="0.24" stroke-width="1" stroke-dasharray="5 6"/>' +
        '<path d="M72 294 C 190 274, 250 238, 340 212 C 430 186, 485 166, 548 132" fill="none" stroke="#38BDF8" stroke-opacity="0.24" stroke-width="1" stroke-dasharray="5 6"/>';

      fg =
        svgGlowPath("M72 266 C 190 246, 250 210, 340 184 C 430 158, 485 138, 548 104", "#38BDF8", 2.4, 8) +
        svgNode(146, 248, 3.0, "#E2E8F0") +
        svgNode(282, 200, 3.4, "#38BDF8") +
        svgNode(412, 162, 3.2, "#BAE6FD") +
        svgNode(512, 120, 2.8, "#FFFFFF");
    }

    /* 07 — TPS Mar 2021: Yuksek kardinalite chord agi + ROC egrisi */
    else if (key === "tps_mar_2021") {
      const cx = 196, cy = 192, r = 104;
      let chords = "";
      let ticks = "";
      const pts = [];
      for (let i = 0; i < 16; i++) {
        const a = (i / 16) * Math.PI * 2;
        pts.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]);
        ticks += '<circle cx="' + pts[i][0].toFixed(1) + '" cy="' + pts[i][1].toFixed(1) + '" r="2.2" fill="' + (i % 3 === 0 ? "#38BDF8" : "#CBD5E1") + '" fill-opacity="0.82"/>';
      }
      const pairs = [[0, 6], [1, 10], [2, 8], [3, 13], [4, 11], [5, 14], [7, 15], [0, 12], [2, 11], [6, 13], [4, 9], [1, 5]];
      pairs.forEach(function (pr, idx) {
        const a = pts[pr[0]], b = pts[pr[1]];
        chords += '<path d="M ' + a[0].toFixed(1) + ' ' + a[1].toFixed(1) + ' Q ' + cx + ' ' + cy + ' ' + b[0].toFixed(1) + ' ' + b[1].toFixed(1) + '" fill="none" stroke="' + (idx % 2 === 0 ? "#38BDF8" : "#93C5FD") + '" stroke-opacity="' + (0.28 + (idx % 3) * 0.14).toFixed(2) + '" stroke-width="' + (idx % 3 === 0 ? "1.4" : "0.9") + '"/>';
      });

      bg =
        '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="none" stroke="#94A3B8" stroke-opacity="0.22" stroke-width="1"/>' +
        '<rect x="364" y="96" width="188" height="188" fill="none" stroke="#94A3B8" stroke-opacity="0.26" stroke-width="1"/>' +
        '<line x1="364" y1="284" x2="552" y2="96" stroke="#94A3B8" stroke-opacity="0.25" stroke-width="1" stroke-dasharray="4 6"/>';

      mid =
        chords + ticks +
        '<path d="M364 284 C 366 158, 412 104, 552 96 L552 284 Z" fill="#38BDF8" fill-opacity="0.09"/>';

      fg =
        svgGlowPath("M364 284 C 366 158, 412 104, 552 96", "#38BDF8", 2.1, 6.5) +
        svgGlowPath("M300 192 L364 192", "#7DD3FC", 1.1, 3.5, "3 4") +
        svgNode(396, 134, 3.4, "#FFFFFF") +
        svgNode(364, 284, 2.5, "#93C5FD") +
        svgNode(552, 96, 2.8, "#38BDF8") +
        '<text x="488" y="272" font-family="Space Grotesk, sans-serif" font-size="9" letter-spacing="1.6" fill="#7DD3FC" fill-opacity="0.72">ROC / AUC</text>';
    }

    /* 08 — San Francisco Crime: Yarimada sokak izgarasi + hotspot radar halkalari */
    else if (key === "sf_crime") {
      const penPath = "M232 82 L318 92 L362 138 L374 202 L358 308 L184 308 L192 224 L204 152 L222 102 Z";
      extraDefs = '<clipPath id="' + uid + '_sf"><path d="' + penPath + '"/></clipPath>';
      let streets = "";
      for (let gx = 190; gx <= 370; gx += 18) {
        streets += '<line x1="' + gx + '" y1="75" x2="' + gx + '" y2="320"/>';
      }
      for (let gy = 92; gy <= 308; gy += 18) {
        streets += '<line x1="175" y1="' + gy + '" x2="385" y2="' + gy + '"/>';
      }

      bg =
        '<path d="M90 148 Q 145 128 195 142 M405 168 Q 475 150 540 164 M402 224 Q 472 208 538 228" fill="none" stroke="#38BDF8" stroke-opacity="0.09" stroke-width="1"/>';

      mid =
        '<path d="' + penPath + '" fill="#0B172C" fill-opacity="0.82"/>' +
        '<g clip-path="url(#' + uid + '_sf)" stroke="#7DD3FC" stroke-opacity="0.28" stroke-width="0.9">' +
        streets +
        '<line x1="186" y1="268" x2="372" y2="128" stroke="#E2E8F0" stroke-opacity="0.72" stroke-width="2"/>' +
        '</g>' +
        svgGlowPath(penPath, "#38BDF8", 1.5, 4.5);

      fg =
        /* 3 Sicak bolge (hotspot) radari */
        '<g fill="none" stroke="#38BDF8">' +
        '<circle cx="298" cy="176" r="14" stroke-opacity="0.75" stroke-width="1.2"/>' +
        '<circle cx="298" cy="176" r="28" stroke-opacity="0.42" stroke-width="1"/>' +
        '<circle cx="298" cy="176" r="44" stroke-opacity="0.20" stroke-width="0.9" stroke-dasharray="4 5"/>' +
        '<circle cx="256" cy="236" r="11" stroke-opacity="0.65" stroke-width="1.1"/>' +
        '<circle cx="256" cy="236" r="24" stroke-opacity="0.30" stroke-width="0.9"/>' +
        '<circle cx="332" cy="128" r="9" stroke-opacity="0.65" stroke-width="1"/>' +
        '<circle cx="332" cy="128" r="20" stroke-opacity="0.26" stroke-width="0.9"/>' +
        '</g>' +
        svgNode(298, 176, 3.6, "#38BDF8") +
        svgNode(256, 236, 3.0, "#BAE6FD") +
        svgNode(332, 128, 2.7, "#FFFFFF");
    }

    /* 09 — Otto Group: 9 farkli urun sinifini ayiran 3D kumeleme (cluster) kristalleri */
    else if (key === "otto") {
      bg =
        '<g stroke="#94A3B8" stroke-opacity="0.16" fill="none" stroke-width="1">' +
        '<polygon points="310,60 478,128 478,256 310,324 142,256 142,128"/>' +
        '<line x1="310" y1="60" x2="310" y2="192"/><line x1="142" y1="256" x2="310" y2="192"/><line x1="478" y1="256" x2="310" y2="192"/>' +
        '</g>';

      const crystals = [
        [182, 146, 18, "#38BDF8"], [262, 114, 15, "#BAE6FD"], [356, 108, 19, "#60A5FA"],
        [434, 156, 16, "#38BDF8"], [310, 190, 23, "#E2E8F0"], [214, 218, 20, "#7DD3FC"],
        [398, 224, 18, "#93C5FD"], [286, 276, 16, "#38BDF8"], [366, 282, 14, "#BAE6FD"]
      ];
      let cLines = "";
      let cPoly = "";
      let cNodes = "";
      crystals.forEach(function (c, i) {
        const x = c[0], y = c[1], r = c[2], col = c[3];
        if (i !== 4) {
          cLines += '<line x1="310" y1="190" x2="' + x + '" y2="' + y + '" stroke="#38BDF8" stroke-opacity="0.22" stroke-width="0.9" stroke-dasharray="3 5"/>';
        }
        cPoly +=
          '<polygon points="' + x + ',' + (y - r) + ' ' + (x + r * 0.86) + ',' + (y - r * 0.15) + ' ' + x + ',' + (y + r) + ' ' + (x - r * 0.86) + ',' + (y - r * 0.15) + '" fill="' + col + '" fill-opacity="0.11" stroke="' + col + '" stroke-opacity="0.85" stroke-width="1.25"/>' +
          '<line x1="' + x + '" y1="' + (y - r) + '" x2="' + x + '" y2="' + (y + r) + '" stroke="' + col + '" stroke-opacity="0.45" stroke-width="0.8"/>' +
          '<line x1="' + (x - r * 0.86) + '" y1="' + (y - r * 0.15) + '" x2="' + (x + r * 0.86) + '" y2="' + (y - r * 0.15) + '" stroke="' + col + '" stroke-opacity="0.45" stroke-width="0.8"/>';
        cNodes += svgNode(x, y - r * 0.1, 2.2, col);
      });
      mid = cLines + cPoly;
      fg = cNodes;
    }

    /* 10 — Santander Customer Satisfaction: Dengesiz dagilim + esik sinyali + hassasiyet radari */
    else if (key === "santander") {
      let bars = "";
      const heights = [150, 134, 108, 72, 46, 30, 19, 13, 10, 8, 7, 14, 24, 11, 8, 6];
      heights.forEach(function (h, i) {
        const bx = 70 + i * 16;
        const rare = i >= 11;
        bars += '<rect x="' + bx + '" y="' + (286 - h) + '" width="10" height="' + h + '" rx="2" fill="' + (rare ? "#38BDF8" : "#64748B") + '" fill-opacity="' + (rare ? "0.65" : "0.24") + '"/>';
      });
      bg = bars + '<line x1="62" y1="286" x2="344" y2="286" stroke="#94A3B8" stroke-opacity="0.28" stroke-width="1"/>';

      mid =
        /* Hassasiyet radari */
        '<g transform="translate(454 186)" fill="none">' +
        '<circle r="86" stroke="#94A3B8" stroke-opacity="0.24" stroke-width="1"/>' +
        '<circle r="58" stroke="#38BDF8" stroke-opacity="0.38" stroke-width="1" stroke-dasharray="4 5"/>' +
        '<circle r="30" stroke="#7DD3FC" stroke-opacity="0.52" stroke-width="1"/>' +
        '<line x1="-86" y1="0" x2="86" y2="0" stroke="#94A3B8" stroke-opacity="0.16"/>' +
        '<line x1="0" y1="-86" x2="0" y2="86" stroke="#94A3B8" stroke-opacity="0.16"/>' +
        '<path d="M0 0 L62 -60 A 86 86 0 0 1 86 0 Z" fill="#38BDF8" fill-opacity="0.16"/>' +
        '<line x1="0" y1="0" x2="62" y2="-60" stroke="#BAE6FD" stroke-width="1.5"/>' +
        '</g>' +
        svgGlowPath("M62 214 L182 214 L212 184 L232 238 L250 112 L268 228 L292 186 L368 186", "#38BDF8", 1.8, 5.5);

      fg =
        '<line x1="250" y1="68" x2="250" y2="306" stroke="#E2E8F0" stroke-opacity="0.72" stroke-width="1.3" stroke-dasharray="5 5"/>' +
        svgNode(250, 112, 3.8, "#FFFFFF") +
        svgNode(492, 152, 3.4, "#38BDF8") +
        svgNode(454, 186, 2.5, "#BAE6FD");
    }

    /* 11 — Disaster Tweets: Radyo kulesi acil durum dalgalari + anlamsal kelime dugumleri */
    else if (key === "disaster_tweets") {
      bg =
        '<line x1="60" y1="306" x2="560" y2="306" stroke="#94A3B8" stroke-opacity="0.22" stroke-width="1"/>' +
        '<g fill="none" stroke="#38BDF8">' +
        '<path d="M222 86 A 56 56 0 0 1 236 164" stroke-opacity="0.8" stroke-width="1.6"/>' +
        '<path d="M254 64 A 102 102 0 0 1 278 202" stroke-opacity="0.58" stroke-width="1.3"/>' +
        '<path d="M294 44 A 152 152 0 0 1 330 238" stroke-opacity="0.38" stroke-width="1.1"/>' +
        '<path d="M138 86 A 56 56 0 0 0 124 164" stroke-opacity="0.45" stroke-width="1.2"/>' +
        '</g>';

      mid =
        /* Kafes radyo kulesi */
        svgGlowPath("M180 106 L142 306 M180 106 L218 306 M160 212 L200 212 M152 258 L208 258 M168 170 L192 170", "#E2E8F0", 1.5, 4.5) +
        '<g stroke="#7DD3FC" stroke-opacity="0.52" stroke-width="0.9">' +
        '<line x1="168" y1="170" x2="200" y2="212"/><line x1="192" y1="170" x2="160" y2="212"/>' +
        '<line x1="160" y1="212" x2="208" y2="258"/><line x1="200" y1="212" x2="152" y2="258"/>' +
        '<line x1="152" y1="258" x2="218" y2="306"/><line x1="208" y1="258" x2="142" y2="306"/>' +
        '</g>' +
        /* Anlamsal dugum baglantilari */
        '<g stroke="#38BDF8" stroke-opacity="0.45" stroke-width="1">' +
        '<line x1="340" y1="138" x2="438" y2="112"/><line x1="340" y1="138" x2="424" y2="208"/>' +
        '<line x1="438" y1="112" x2="520" y2="164"/><line x1="424" y1="208" x2="520" y2="164"/>' +
        '<line x1="424" y1="208" x2="486" y2="268"/><line x1="286" y1="242" x2="424" y2="208"/>' +
        '</g>';

      fg =
        svgNode(180, 106, 4.2, "#38BDF8") +
        '<rect x="312" y="128" width="56" height="20" rx="10" fill="#0A182D" stroke="#38BDF8" stroke-opacity="0.72" stroke-width="1"/>' +
        '<rect x="410" y="102" width="56" height="20" rx="10" fill="#0A182D" stroke="#93C5FD" stroke-opacity="0.65" stroke-width="1"/>' +
        '<rect x="394" y="198" width="60" height="20" rx="10" fill="#0A182D" stroke="#38BDF8" stroke-opacity="0.72" stroke-width="1"/>' +
        '<rect x="492" y="154" width="54" height="20" rx="10" fill="#0A182D" stroke="#E2E8F0" stroke-opacity="0.62" stroke-width="1"/>' +
        svgNode(286, 242, 2.8, "#7DD3FC") +
        svgNode(486, 268, 2.6, "#BAE6FD");
    }

    /* 12 — Bags of Popcorn: Duygu polaritesi (+ / -) + film seridi + kelime vektor bulutu */
    else if (key === "popcorn") {
      bg =
        '<line x1="56" y1="194" x2="564" y2="194" stroke="#E2E8F0" stroke-opacity="0.32" stroke-width="1" stroke-dasharray="5 6"/>' +
        '<text x="58" y="182" font-family="Space Grotesk, sans-serif" font-size="10" fill="#7DD3FC" fill-opacity="0.75">+ POSITIVE</text>' +
        '<text x="58" y="212" font-family="Space Grotesk, sans-serif" font-size="10" fill="#94A3B8" fill-opacity="0.65">- NEGATIVE</text>';

      let holes = "";
      for (let i = 0; i < 14; i++) {
        const x = 98 + i * 32;
        const y = 166 + Math.sin(i * 0.45) * 14;
        holes +=
          '<rect x="' + x.toFixed(1) + '" y="' + (y - 24).toFixed(1) + '" width="8" height="5" rx="1" fill="#E2E8F0" fill-opacity="0.52"/>' +
          '<rect x="' + x.toFixed(1) + '" y="' + (y + 20).toFixed(1) + '" width="8" height="5" rx="1" fill="#38BDF8" fill-opacity="0.45"/>' +
          '<line x1="' + (x + 16).toFixed(1) + '" y1="' + (y - 28).toFixed(1) + '" x2="' + (x + 16).toFixed(1) + '" y2="' + (y + 28).toFixed(1) + '" stroke="#93C5FD" stroke-opacity="0.22" stroke-width="1"/>';
      }
      mid =
        svgGlowPath("M82 142 Q 210 112 310 144 T 540 136", "#7DD3FC", 1.3, 4) +
        svgGlowPath("M82 204 Q 210 174 310 206 T 540 198", "#38BDF8", 1.3, 4) +
        holes;

      let vecs = "";
      const pos = [[164, 98], [218, 80], [268, 108], [326, 76], [398, 92], [448, 82]];
      const neg = [[178, 286], [244, 266], [312, 294], [380, 272], [442, 292], [492, 264]];
      pos.forEach(function (pt, i) {
        vecs += '<line x1="' + pt[0] + '" y1="' + pt[1] + '" x2="' + pt[0] + '" y2="194" stroke="#38BDF8" stroke-opacity="0.22" stroke-width="0.9"/>';
        vecs += svgNode(pt[0], pt[1], i % 2 === 0 ? 3.2 : 2.3, "#38BDF8");
      });
      neg.forEach(function (pt, i) {
        vecs += '<line x1="' + pt[0] + '" y1="' + pt[1] + '" x2="' + pt[0] + '" y2="194" stroke="#94A3B8" stroke-opacity="0.18" stroke-width="0.9"/>';
        vecs += svgNode(pt[0], pt[1], i % 2 === 0 ? 2.8 : 2.1, "#94A3B8");
      });
      fg = vecs;
    }

    /* 13 — Spooky Author: Gotik murekkep dalgasi + 3 yazarin stilometri frekans cubuklari */
    else if (key === "spooky") {
      bg =
        '<path d="M210 318 L210 170 Q 210 86 310 56 Q 410 86 410 170 L410 318" fill="none" stroke="#94A3B8" stroke-opacity="0.16" stroke-width="1"/>' +
        '<path d="M236 318 L236 178 Q 236 112 310 86 Q 384 112 384 178 L384 318" fill="none" stroke="#38BDF8" stroke-opacity="0.12" stroke-width="1"/>';

      mid =
        svgGlowPath("M64 162 C 138 92, 198 228, 286 146 C 362 76, 422 222, 554 126", "#E2E8F0", 1.8, 5.5) +
        svgGlowPath("M64 178 C 148 118, 206 244, 294 168 C 368 104, 428 238, 554 148", "#38BDF8", 1.2, 4) +
        svgGlowPath("M64 194 C 158 142, 214 256, 302 188 C 374 132, 434 252, 554 172", "#60A5FA", 0.9, 3);

      let spec = "";
      const groups = [
        { x: 112, col: "#E2E8F0", hs: [26, 44, 34, 58, 22, 48] },
        { x: 266, col: "#38BDF8", hs: [46, 28, 64, 38, 54, 30] },
        { x: 420, col: "#93C5FD", hs: [20, 52, 32, 42, 60, 26] }
      ];
      groups.forEach(function (g) {
        g.hs.forEach(function (h, i) {
          spec += '<rect x="' + (g.x + i * 14) + '" y="' + (314 - h) + '" width="8" height="' + h + '" rx="2" fill="' + g.col + '" fill-opacity="0.58"/>';
        });
      });
      fg = spec +
        svgNode(152, 134, 2.7, "#E2E8F0") +
        svgNode(306, 134, 3.2, "#38BDF8") +
        svgNode(454, 174, 2.6, "#BAE6FD");
    }

    /* 14 — Digit Recognizer: Piksel izgarasi + katman katman daralan CNN ozellik haritalari */
    else if (key === "digit") {
      function isoPt(x0, y0, col, row, sz) {
        return [x0 + col * sz * 0.85 + row * sz * 0.34, y0 + row * sz * 0.92 - col * sz * 0.24];
      }
      const grid8 = [
        [0, 1, 1, 1, 1, 0],
        [1, 0, 0, 0, 0, 1],
        [1, 0, 0, 0, 0, 1],
        [0, 1, 1, 1, 1, 0],
        [1, 0, 0, 0, 0, 1],
        [1, 0, 0, 0, 0, 1],
        [0, 1, 1, 1, 1, 0]
      ];
      let cells = "";
      for (let r = 0; r < 7; r++) {
        for (let c = 0; c < 6; c++) {
          const p0 = isoPt(96, 130, c, r, 21);
          const p1 = isoPt(96, 130, c + 1, r, 21);
          const p2 = isoPt(96, 130, c + 1, r + 1, 21);
          const p3 = isoPt(96, 130, c, r + 1, 21);
          const on = grid8[r][c] === 1;
          cells += '<polygon points="' +
            p0[0].toFixed(1) + ',' + p0[1].toFixed(1) + ' ' +
            p1[0].toFixed(1) + ',' + p1[1].toFixed(1) + ' ' +
            p2[0].toFixed(1) + ',' + p2[1].toFixed(1) + ' ' +
            p3[0].toFixed(1) + ',' + p3[1].toFixed(1) +
            '" fill="' + (on ? "#38BDF8" : "#0F172A") + '" fill-opacity="' + (on ? "0.72" : "0.45") + '" stroke="' + (on ? "#BAE6FD" : "#475569") + '" stroke-opacity="' + (on ? "0.9" : "0.35") + '" stroke-width="0.9"/>';
        }
      }
      bg =
        '<g stroke="#38BDF8" stroke-opacity="0.16" stroke-width="0.9" stroke-dasharray="3 5">' +
        '<line x1="208" y1="126" x2="310" y2="128"/><line x1="242" y1="246" x2="310" y2="244"/>' +
        '<line x1="358" y1="138" x2="438" y2="152"/><line x1="358" y1="234" x2="438" y2="220"/>' +
        '</g>';

      mid =
        cells +
        /* 3 daralan CNN ozellik haritasi katmani */
        '<g fill="#0EA5E9" fill-opacity="0.12" stroke="#38BDF8" stroke-width="1.2">' +
        '<polygon points="300,132 344,120 364,232 320,244"/>' +
        '<polygon points="312,126 356,114 376,226 332,238" stroke="#BAE6FD"/>' +
        '<polygon points="418,154 452,146 468,218 434,226"/>' +
        '</g>';

      let logits = "";
      for (let d = 0; d < 10; d++) {
        const ly = 96 + d * 21;
        const win = d === 8;
        logits += '<line x1="494" y1="' + ly + '" x2="' + (win ? 548 : 508 + seeded(d + 2) * 16).toFixed(1) + '" y2="' + ly + '" stroke="' + (win ? "#38BDF8" : "#64748B") + '" stroke-width="' + (win ? "4.5" : "2.5") + '" stroke-linecap="round"/>';
      }
      fg = logits + svgNode(548, 96 + 8 * 21, 3.6, "#FFFFFF");
    }

    /* 15 — TMDB Box Office: Gise hasilati buyume egrisi + sinematik isik huzmesi */
    else if (key === "tmdb") {
      extraDefs =
        '<linearGradient id="' + uid + '_beam" x1="0%" y1="100%" x2="100%" y2="0%">' +
        '<stop offset="0%" stop-color="#38BDF8" stop-opacity="0.28"/>' +
        '<stop offset="65%" stop-color="#93C5FD" stop-opacity="0.06"/>' +
        '<stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>' +
        '</linearGradient>';

      bg =
        '<g stroke="#94A3B8" stroke-opacity="0.16" stroke-width="0.9">' +
        '<line x1="88" y1="294" x2="546" y2="294"/><line x1="88" y1="294" x2="88" y2="76"/>' +
        '<line x1="88" y1="238" x2="546" y2="238" stroke-dasharray="3 6"/>' +
        '<line x1="88" y1="182" x2="546" y2="182" stroke-dasharray="3 6"/>' +
        '<line x1="88" y1="126" x2="546" y2="126" stroke-dasharray="3 6"/>' +
        '</g>';

      mid =
        /* Sinematik projektor isik huzmesi */
        '<polygon points="88,294 358,68 552,166" fill="url(#' + uid + '_beam)"/>' +
        '<line x1="88" y1="294" x2="358" y2="68" stroke="#BAE6FD" stroke-opacity="0.28" stroke-width="1"/>' +
        '<line x1="88" y1="294" x2="552" y2="166" stroke="#38BDF8" stroke-opacity="0.22" stroke-width="1"/>' +
        '<path d="M138 286 L138 266 M228 286 L228 242 M324 286 L324 202 M424 286 L424 148 M506 286 L506 98" stroke="#7DD3FC" stroke-opacity="0.32" stroke-width="2"/>';

      fg =
        svgGlowPath("M88 294 C 190 286, 290 250, 386 184 C 446 144, 492 108, 536 88", "#38BDF8", 2.3, 7) +
        svgNode(228, 260, 2.5, "#93C5FD") +
        svgNode(386, 184, 3.2, "#BAE6FD") +
        svgNode(506, 102, 3.8, "#FFFFFF");
    }

    /* 16 — Mercedes-Benz Greener Manufacturing: Aerodinamik ruzgar tuneli + optimizasyon gostergesi */
    else if (key === "mercedes") {
      bg =
        '<g stroke="#64748B" stroke-opacity="0.14" stroke-width="0.9">' +
        '<line x1="54" y1="258" x2="564" y2="258"/>' +
        '<line x1="54" y1="108" x2="430" y2="108" stroke-dasharray="4 7"/>' +
        '</g>';

      mid =
        /* Minimalist coupe siluet tel kafesi */
        svgGlowPath("M148 248 L194 218 L272 194 L352 198 L412 224 L438 246 L148 248 Z", "#E2E8F0", 1.3, 4) +
        /* Laminar ruzgar tuneli akis cizgileri */
        svgGlowPath("M56 232 C 138 228, 178 190, 274 176 C 354 164, 424 188, 560 198", "#38BDF8", 1.7, 5) +
        svgGlowPath("M56 208 C 142 204, 188 168, 282 154 C 362 142, 434 168, 560 176", "#7DD3FC", 1.3, 4) +
        svgGlowPath("M56 184 C 148 180, 196 146, 290 132 C 370 122, 442 146, 560 152", "#93C5FD", 1.0, 3) +
        svgGlowPath("M56 248 C 122 248, 146 254, 448 254 C 492 254, 528 242, 560 228", "#60A5FA", 1.0, 3);

      fg =
        /* Test suresi optimizasyon gostergesi */
        '<g transform="translate(502 98)" fill="none">' +
        '<circle r="38" stroke="#94A3B8" stroke-opacity="0.22" stroke-width="2.5"/>' +
        '<path d="M0 -38 A 38 38 0 1 1 -32 20" stroke="#38BDF8" stroke-width="3" stroke-linecap="round"/>' +
        '<circle r="3" fill="#FFFFFF"/>' +
        '</g>' +
        svgNode(274, 176, 3.0, "#38BDF8") +
        svgNode(412, 224, 2.5, "#BAE6FD") +
        '<text x="486" y="102" font-family="Space Grotesk, sans-serif" font-size="10" fill="#BAE6FD" letter-spacing="1">OPT</text>';
    }

    /* 17 — TPS Jan 2021: Bimodal olasilik yogunluk tepeleri + puruzsuz regresyon yuzeyi */
    else if (key === "tps_jan_2021") {
      bg =
        '<g stroke="#64748B" stroke-opacity="0.14" stroke-width="0.85">' +
        '<line x1="68" y1="306" x2="552" y2="306"/><line x1="108" y1="264" x2="512" y2="264"/>' +
        '<line x1="148" y1="222" x2="472" y2="222"/>' +
        '</g>';

      let ridges = "";
      for (let i = 0; i < 7; i++) {
        const yOff = 152 + i * 24;
        const amp1 = 68 - i * 4.5;
        const amp2 = 82 - i * 6.5;
        const x0 = 96 + (i - 3) * 10;
        const x1 = 524 + (i - 3) * 10;
        const midX = (x0 + x1) * 0.5;
        const d =
          "M " + x0 + " " + yOff +
          " C " + (x0 + 68) + " " + yOff + ", " + (x0 + 78) + " " + (yOff - amp1) + ", " + (x0 + 132) + " " + (yOff - amp1) +
          " C " + (x0 + 180) + " " + (yOff - amp1) + ", " + (midX - 18) + " " + (yOff - 8) + ", " + midX + " " + (yOff - 10) +
          " C " + (midX + 26) + " " + (yOff - 12) + ", " + (x1 - 150) + " " + (yOff - amp2) + ", " + (x1 - 106) + " " + (yOff - amp2) +
          " C " + (x1 - 62) + " " + (yOff - amp2) + ", " + (x1 - 52) + " " + yOff + ", " + x1 + " " + yOff;
        ridges +=
          '<path d="' + d + '" fill="#071226" fill-opacity="0.72" stroke="' + (i === 3 ? "#BAE6FD" : "#38BDF8") + '" stroke-opacity="' + (0.34 + i * 0.08).toFixed(2) + '" stroke-width="' + (i === 3 ? "2" : "1.2") + '"/>';
      }
      mid = ridges;
      fg =
        svgGlowPath("M228 84 C 242 156, 250 198, 256 232", "#7DD3FC", 1.1, 3.5, "3 4") +
        svgGlowPath("M416 70 C 424 148, 434 196, 444 232", "#38BDF8", 1.1, 3.5, "3 4") +
        svgNode(228, 152, 3.2, "#E2E8F0") +
        svgNode(416, 134, 3.8, "#38BDF8");
    }

    /* 18 — NYC Taxi Trip Duration: Manhattan cadde izgarasi + Haversine rota cizgisi */
    else if (key === "nyc_taxi") {
      const mPoly = "M132 288 L224 102 L486 102 L394 288 Z";
      extraDefs = '<clipPath id="' + uid + '_ny"><path d="' + mPoly + '"/></clipPath>';
      let grid = "";
      for (let i = 0; i <= 14; i++) {
        const y = 102 + i * 13.5;
        grid += '<line x1="120" y1="' + y.toFixed(1) + '" x2="500" y2="' + y.toFixed(1) + '"/>';
      }
      for (let j = 0; j <= 8; j++) {
        const bx = 132 + j * 32.5;
        grid += '<line x1="' + bx.toFixed(1) + '" y1="288" x2="' + (bx + 92).toFixed(1) + '" y2="102"/>';
      }
      bg = '<path d="M64 294 L168 82 M464 296 L562 96" stroke="#38BDF8" stroke-opacity="0.1" stroke-width="2"/>';

      mid =
        '<path d="' + mPoly + '" fill="#081427" fill-opacity="0.82"/>' +
        '<g clip-path="url(#' + uid + '_ny)" stroke="#7DD3FC" stroke-opacity="0.28" stroke-width="0.9">' + grid + '</g>' +
        svgGlowPath(mPoly, "#60A5FA", 1.3, 4) +
        /* Alt L1 Manhattan sokak rotasi */
        '<path d="M210 256 L296 256 L354 140 L414 140" fill="none" stroke="#94A3B8" stroke-opacity="0.65" stroke-width="1.3" stroke-dasharray="4 5"/>';

      fg =
        /* Parlayan Haversine rota yayı */
        svgGlowPath("M210 256 Q 272 86 414 140", "#38BDF8", 2.4, 8) +
        '<circle cx="210" cy="256" r="14" fill="none" stroke="#BAE6FD" stroke-opacity="0.45" stroke-width="1"/>' +
        '<circle cx="414" cy="140" r="14" fill="none" stroke="#38BDF8" stroke-opacity="0.52" stroke-width="1"/>' +
        svgNode(210, 256, 3.6, "#FFFFFF") +
        svgNode(414, 140, 3.8, "#38BDF8") +
        svgNode(296, 144, 2.2, "#7DD3FC");
    }

    /* 19 — Bike Sharing Demand: 24 saatlik dongusel talep kadrani + zirve saat dalgalari */
    else if (key === "bike_sharing") {
      const cx = 310, cy = 192;
      let ticks = "";
      for (let h = 0; h < 24; h++) {
        const a = (h / 24) * Math.PI * 2 - Math.PI / 2;
        const maj = h % 6 === 0;
        const r1 = maj ? 112 : 118;
        const r2 = 128;
        ticks += '<line x1="' + (cx + Math.cos(a) * r1).toFixed(1) + '" y1="' + (cy + Math.sin(a) * r1).toFixed(1) + '" x2="' + (cx + Math.cos(a) * r2).toFixed(1) + '" y2="' + (cy + Math.sin(a) * r2).toFixed(1) + '" stroke="' + (maj ? "#BAE6FD" : "#94A3B8") + '" stroke-opacity="' + (maj ? "0.7" : "0.28") + '" stroke-width="' + (maj ? "1.6" : "0.9") + '"/>';
      }
      function polarWave(offsetR, amp1, amp2) {
        let d = "";
        for (let s = 0; s <= 72; s++) {
          const u = (s / 72) * Math.PI * 2;
          const a = u - Math.PI / 2;
          const morning = Math.exp(-Math.pow(((u / (Math.PI * 2)) * 24 - 8.2) / 1.9, 2));
          const evening = Math.exp(-Math.pow(((u / (Math.PI * 2)) * 24 - 17.5) / 2.2, 2));
          const rr = offsetR + morning * amp1 + evening * amp2;
          const px = cx + Math.cos(a) * rr;
          const py = cy + Math.sin(a) * rr;
          d += (s === 0 ? "M" : "L") + px.toFixed(1) + " " + py.toFixed(1) + " ";
        }
        return d + "Z";
      }

      bg =
        '<circle cx="' + cx + '" cy="' + cy + '" r="128" fill="none" stroke="#94A3B8" stroke-opacity="0.16" stroke-width="1"/>' +
        '<circle cx="' + cx + '" cy="' + cy + '" r="88" fill="none" stroke="#38BDF8" stroke-opacity="0.12" stroke-width="1" stroke-dasharray="3 6"/>' +
        '<circle cx="' + cx + '" cy="' + cy + '" r="52" fill="none" stroke="#94A3B8" stroke-opacity="0.16" stroke-width="1"/>' +
        ticks;

      const outerD = polarWave(56, 48, 56);
      const innerD = polarWave(42, 30, 36);
      mid =
        '<path d="' + outerD + '" fill="#38BDF8" fill-opacity="0.10"/>' +
        svgGlowPath(outerD, "#38BDF8", 2.0, 6) +
        svgGlowPath(innerD, "#E2E8F0", 1.2, 3.5);

      const a8 = (8.2 / 24) * Math.PI * 2 - Math.PI / 2;
      const a17 = (17.5 / 24) * Math.PI * 2 - Math.PI / 2;
      fg =
        '<line x1="' + cx + '" y1="' + cy + '" x2="' + (cx + Math.cos(a17) * 112).toFixed(1) + '" y2="' + (cy + Math.sin(a17) * 112).toFixed(1) + '" stroke="#BAE6FD" stroke-opacity="0.55" stroke-width="1.2"/>' +
        svgNode(cx + Math.cos(a8) * 104, cy + Math.sin(a8) * 104, 3.4, "#BAE6FD") +
        svgNode(cx + Math.cos(a17) * 112, cy + Math.sin(a17) * 112, 3.8, "#38BDF8") +
        svgNode(cx, cy, 2.8, "#FFFFFF");
    }

    /* 20 — Store Sales: Coklu zaman serisi tahmin bandi + mevsimsellik dalgalari */
    else {
      bg =
        '<g stroke="#64748B" stroke-opacity="0.14" stroke-width="0.9">' +
        '<line x1="60" y1="286" x2="564" y2="286"/><line x1="60" y1="226" x2="564" y2="226" stroke-dasharray="3 6"/>' +
        '<line x1="60" y1="166" x2="564" y2="166" stroke-dasharray="3 6"/><line x1="60" y1="106" x2="564" y2="106" stroke-dasharray="3 6"/>' +
        '</g>' +
        '<line x1="364" y1="68" x2="364" y2="296" stroke="#E2E8F0" stroke-opacity="0.45" stroke-width="1.2" stroke-dasharray="5 5"/>';

      mid =
        /* 95% ve 80% tahmin guven araligi bandi */
        '<path d="M364 166 Q 448 124 556 76 L556 208 Q 448 192 364 166 Z" fill="#38BDF8" fill-opacity="0.08"/>' +
        '<path d="M364 166 Q 452 138 556 106 L556 178 Q 452 178 364 166 Z" fill="#38BDF8" fill-opacity="0.15"/>' +
        /* Gecmis coklu mevsimsellik serileri */
        svgGlowPath("M64 252 Q 112 206 160 232 T 258 196 T 364 166", "#38BDF8", 2.0, 6) +
        svgGlowPath("M64 274 Q 118 242 170 258 T 274 232 T 364 214", "#93C5FD", 1.15, 3.5) +
        svgGlowPath("M64 222 Q 110 184 156 206 T 252 172 T 364 140", "#64748B", 1.0, 2.5);

      fg =
        svgGlowPath("M364 166 Q 452 152 556 138", "#FFFFFF", 1.8, 5.5, "6 4") +
        svgNode(364, 166, 3.8, "#38BDF8") +
        svgNode(456, 152, 2.8, "#BAE6FD") +
        svgNode(556, 138, 3.4, "#FFFFFF") +
        '<text x="374" y="84" font-family="Space Grotesk, sans-serif" font-size="9" letter-spacing="1.6" fill="#7DD3FC" fill-opacity="0.72">FORECAST HORIZON</text>';
    }

    return { extraDefs: extraDefs, bg: bg, mid: mid, fg: fg };
  }

  function buildCoverArt(p) {
    const key = resolveSceneKey(p);
    const uid = "sc_" + String(p.id || key).replace(/[^a-zA-Z0-9_-]/g, "") + "_" + key;
    const sc = buildUniqueScene(key, uid);
    const domainTag = String(p.domain_short || p.domain || "AI").toUpperCase();

    return (
      '<svg class="card-art-svg" viewBox="0 0 620 388" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">' +
      '<defs>' +
      '<radialGradient id="' + uid + '_bg" cx="56%" cy="38%" r="76%">' +
      '<stop offset="0%" stop-color="#0F2544" stop-opacity="0.92"/>' +
      '<stop offset="56%" stop-color="#081020" stop-opacity="0.98"/>' +
      '<stop offset="100%" stop-color="#03060D"/>' +
      '</radialGradient>' +
      '<pattern id="' + uid + '_grid" width="34" height="34" patternUnits="userSpaceOnUse">' +
      '<path d="M 34 0 L 0 0 0 34" fill="none" stroke="#94A3B8" stroke-opacity="0.065" stroke-width="0.9"/>' +
      '</pattern>' +
      sc.extraDefs +
      '</defs>' +
      '<rect x="-32" y="-32" width="684" height="452" fill="url(#' + uid + '_bg)"/>' +
      '<rect x="-32" y="-32" width="684" height="452" fill="url(#' + uid + '_grid)"/>' +
      '<g class="sc-bg">' + sc.bg + '</g>' +
      '<g class="sc-mid">' + sc.mid + '</g>' +
      '<g class="sc-fg">' + sc.fg + '</g>' +
      '<text x="30" y="352" font-family="Space Grotesk, sans-serif" font-size="11.5" letter-spacing="3.6" fill="#E2E8F0" fill-opacity="0.34">' +
      esc(domainTag) + ' // ' + esc(p.id) +
      '</text></svg>'
    );
  }

  /* 5. Filtreler ve 2x10 kartlar */
  const DOMAIN_FILTERS = [
    { key: "ALL", label: "All (20)" },
    { key: "Tabular Classification", label: "Tabular (10)" },
    { key: "Regression", label: "Regression (4)" },
    { key: "Natural Language Processing", label: "NLP (3)" },
    { key: "Time Series Forecasting", label: "Time Series (2)" },
    { key: "Computer Vision", label: "Computer Vision (1)" }
  ];

  let activeFilter = "ALL";
  const filterBar = document.getElementById("filter-bar");
  const workGrid = document.getElementById("work-grid");

  function renderFilters() {
    filterBar.innerHTML = DOMAIN_FILTERS.map(function (f) {
      return '<button type="button" class="filter-pill ' +
        (activeFilter === f.key ? 'active' : '') +
        '" data-key="' + esc(f.key) + '">' + esc(f.label) + '</button>';
    }).join("");

    filterBar.querySelectorAll(".filter-pill").forEach(function (btn) {
      btn.addEventListener("click", function () {
        activeFilter = btn.getAttribute("data-key");
        renderFilters();
        renderCards();
      });
    });
  }

  let cardHovered = false;

  const PROJECT_CARD_DATA = {
    titanic: {
      badge: "Accuracy",
      summary: "Leak-free survival classification using passenger demographics, ticket fares, and family dynamics.",
      score: "CV Accuracy: 85.41%"
    },
    spaceship: {
      badge: "Accuracy",
      summary: "Interdimensional transport prediction based on passenger cabin location, cryosleep, and luxury spending.",
      score: "CV Accuracy: 81.05%"
    },
    tps_apr_2021: {
      badge: "Accuracy",
      summary: "Large-scale synthetic tabular survival classification optimized with gradient boosting and ticket prefix features.",
      score: "CV Accuracy: 78.31%"
    },
    forest_cover: {
      badge: "Accuracy",
      summary: "Multi-class cartographic forest cover classification from terrain elevation, slope, and soil type features.",
      score: "Val Accuracy: 88.62%"
    },
    leaf: {
      badge: "Log Loss",
      summary: "Botanical species identification across 99 classes combining margin, shape, and texture feature vectors.",
      score: "CV Log Loss: 0.0252"
    },
    dont_overfit: {
      badge: "ROC AUC",
      summary: "High-dimensional binary classification on 300 continuous features using regularized L1 models to prevent overfitting.",
      score: "CV ROC AUC: 0.8482"
    },
    tps_mar_2021: {
      badge: "ROC AUC",
      summary: "High-cardinality categorical and continuous feature modeling using out-of-fold target encoding and boosting.",
      score: "Val ROC AUC: 0.8919"
    },
    sf_crime: {
      badge: "Log Loss",
      summary: "Multi-class spatiotemporal crime category prediction across 39 classes using police district and coordinate features.",
      score: "Val Log Loss: 2.2385"
    },
    otto: {
      badge: "Log Loss",
      summary: "Multi-class e-commerce product categorization across 9 classes using engineered count aggregations and XGBoost.",
      score: "Val Log Loss: 0.4517"
    },
    santander: {
      badge: "ROC AUC",
      summary: "Imbalanced banking customer satisfaction prediction leveraging feature selection and tuned tree ensembles.",
      score: "CV ROC AUC: 0.8414"
    },
    disaster_tweets: {
      badge: "F1 Score",
      summary: "Real-time disaster tweet classification combining negation-aware lemmatization, TF-IDF, and Complement Naive Bayes.",
      score: "CV F1 Score: 0.7607"
    },
    popcorn: {
      badge: "ROC AUC",
      summary: "IMDb movie review sentiment analysis trained on 100,000 labeled and unlabeled reviews using Calibrated Linear SVC.",
      score: "CV ROC AUC: 0.9629"
    },
    spooky: {
      badge: "Log Loss",
      summary: "Stylometric authorship attribution distinguishing Poe, Lovecraft, and Shelley via punctuation frequencies and TF-IDF.",
      score: "CV Log Loss: 0.3634"
    },
    digit: {
      badge: "Accuracy",
      summary: "Handwritten digit recognition using a data-augmented Convolutional Neural Network (CNN) architecture.",
      score: "Val Accuracy: 99.49%"
    },
    tmdb: {
      badge: "RMSLE",
      summary: "Worldwide movie box office revenue forecasting combining studio metadata, cast counts, and SVD text embeddings.",
      score: "CV RMSLE: 1.6830"
    },
    mercedes: {
      badge: "R2 Score",
      summary: "Vehicle testing bench duration regression utilizing target encoding and TruncatedSVD dimensionality reduction.",
      score: "CV R2 Score: 0.5916"
    },
    tps_jan_2021: {
      badge: "RMSE",
      summary: "Continuous multimodal target regression modeled with PCA components, KMeans distances, and tuned XGBoost.",
      score: "Val RMSE: 0.6989"
    },
    nyc_taxi: {
      badge: "RMSLE",
      summary: "Urban trip duration forecasting integrating Haversine distances, bearing angles, and MiniBatchKMeans spatial clusters.",
      score: "Val RMSLE: 0.2890"
    },
    bike_sharing: {
      badge: "RMSLE",
      summary: "Hourly bike rental demand forecasting using cyclical time transformations, rush-hour indicators, and weather comfort indices.",
      score: "Val RMSLE: 0.2880"
    },
    store_sales: {
      badge: "RMSLE",
      summary: "Multi-store retail sales forecasting leveraging 16-day horizon lag features, rolling statistics, oil prices, and payday signals.",
      score: "Val RMSLE: 0.4059"
    }
  };

  function renderCards() {
    const list = activeFilter === "ALL"
      ? PROJECTS
      : PROJECTS.filter(function (p) { return p.domain === activeFilter; });

    workGrid.innerHTML = list.map(function (p) {
      const meta = PROJECT_CARD_DATA[resolveSceneKey(p)];
      const badgeText = meta ? meta.badge : p.metric;
      const summaryText = meta ? meta.summary : p.summary;
      const scoreText = meta
        ? meta.score
        : (p.metric_value !== null && p.metric_value !== undefined
            ? p.metric + ": " + p.metric_value
            : p.metric);

      return (
        '<article class="project-card" data-slug="' + esc(p.slug) + '">' +
        '<div class="card-visual">' +
        buildCoverArt(p) +
        '<img class="cover-img" src="/app/' + esc(p.cover) + '" alt="' + esc(p.title) + '" loading="lazy" onerror="this.remove()" />' +
        '<div class="card-sheen"></div>' +
        '<div class="card-top-meta">' +
        '<span class="card-idx">#' + esc(p.id) + '</span>' +
        '<span class="card-metric">' + esc(badgeText) + '</span>' +
        '</div></div>' +
        '<div class="card-body">' +
        '<div class="card-domain">' + esc(p.domain) + '</div>' +
        '<h3 class="card-title"><span class="title-arrow" aria-hidden="true">&rarr;</span><span class="title-text">' + esc(p.title) + '</span></h3>' +
        '<p class="card-summary">' + esc(summaryText) + '</p>' +
        '<div class="card-foot">' +
        '<span class="card-score">' + esc(scoreText) + '</span>' +
        '<span class="card-cta">Try Live &rarr;</span>' +
        '</div></div></article>'
      );
    }).join("");

    const MAX_TILT = 1.5;

    workGrid.querySelectorAll(".project-card").forEach(function (card) {
      card.addEventListener("mouseenter", function () {
        cardHovered = true;
        card.classList.add("is-tilting");
        card.style.transform = "perspective(2500px) rotateX(0deg) rotateY(0deg) scale(1.0)";
      });
      card.addEventListener("mousemove", function (e) {
        const r = card.getBoundingClientRect();
        const px = (e.clientX - r.left) / r.width;
        const py = (e.clientY - r.top) / r.height;
        const nx = (px - 0.5) * 2;
        const ny = (py - 0.5) * 2;
        const rx = -ny * MAX_TILT;
        const ry = nx * MAX_TILT;
        card.style.transform =
          "perspective(2500px) rotateX(" + rx.toFixed(2) + "deg) rotateY(" + ry.toFixed(2) + "deg) scale(1.0)";
        card.style.setProperty("--mx", (px * 100).toFixed(1) + "%");
        card.style.setProperty("--my", (py * 100).toFixed(1) + "%");
        card.style.setProperty("--px", nx.toFixed(3));
        card.style.setProperty("--py", ny.toFixed(3));
      });
      card.addEventListener("mouseleave", function () {
        cardHovered = false;
        card.classList.remove("is-tilting");
        card.style.transform = "perspective(2500px) rotateX(0deg) rotateY(0deg) scale(1.0)";
        card.style.setProperty("--px", "0");
        card.style.setProperty("--py", "0");
      });
      card.addEventListener("click", function () {
        openProject(card.getAttribute("data-slug"));
      });
    });
  }   

  document.querySelectorAll(".nav-links a[data-filter]").forEach(function (link) {
    link.addEventListener("click", function () {
      activeFilter = link.getAttribute("data-filter");
      renderFilters();
      renderCards();
      scrollToEl("featured-work");
    });
  });
  document.querySelector('.nav-links a[data-scroll="featured-work"]').addEventListener("click", function () {
    activeFilter = "ALL";
    renderFilters();
    renderCards();
    scrollToEl("featured-work");
  });

  renderFilters();
  renderCards();

/* 6. Real-time Frameless 4D Tesseract (Translucent Facets, Rim Light, Depth Shadow & Q Tail) */
  const tCanvas = document.getElementById("tesseract-canvas");
  const tCtx = tCanvas.getContext("2d");

  const vertices4D = [];
  for (let i = 0; i < 16; i++) {
    vertices4D.push([
      (i & 1) ? 1 : -1,
      (i & 2) ? 1 : -1,
      (i & 4) ? 1 : -1,
      (i & 8) ? 1 : -1
    ]);
  }

  const edges4D = [];
  for (let i = 0; i < 16; i++) {
    for (let j = i + 1; j < 16; j++) {
      const diff = i ^ j;
      if (diff === 1 || diff === 2 || diff === 4 || diff === 8) {
        edges4D.push([i, j, diff === 8 ? "bridge" : ((i & 8) ? "outer" : "inner")]);
      }
    }
  }

  /* Her alt kupun 6 yuzu (dongusel sirada) */
  const CUBE_FACES = [
    [0, 2, 6, 4],
    [1, 3, 7, 5],
    [0, 1, 5, 4],
    [2, 3, 7, 6],
    [0, 1, 3, 2],
    [4, 5, 7, 6]
  ];

  let mxNorm = 0, myNorm = 0, targetMx = 0, targetMy = 0;
  window.addEventListener("pointermove", function (e) {
    targetMx = (e.clientX / window.innerWidth - 0.5) * 2;
    targetMy = (e.clientY / window.innerHeight - 0.5) * 2;
  }, { passive: true });

  function resizeTesseract() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const rect = tCanvas.getBoundingClientRect();
    tCanvas.width = Math.max(1, Math.floor(rect.width * dpr));
    tCanvas.height = Math.max(1, Math.floor(rect.height * dpr));
    tCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  resizeTesseract();
  window.addEventListener("resize", resizeTesseract);
  if (typeof ResizeObserver !== "undefined") {
    new ResizeObserver(resizeTesseract).observe(tCanvas);
  }

let angleT = 0;
  let lastFrameTs = 0;

  const _CUBE_FACES = [
    [0, 2, 6, 4],
    [1, 3, 7, 5],
    [0, 1, 5, 4],
    [2, 3, 7, 6],
    [0, 1, 3, 2],
    [4, 5, 7, 6]
  ];

  /* 3D Kuantum Kuyruklu Yildiz (Quantum Orbiting Comet) Ayarlari */
  const COMET_RX = 2.24;          /* Yorunge yatay yaricapi */
  const COMET_RY = 1.84;          /* Yorunge derinlik/dikey yaricapi */
  const COMET_SPEED = 1.18;       /* rad/sn (tam tur ~5.3 sn) */
  const TRAIL_LIFE = 1.72;        /* Kuyrugun erime suresi (sn) */
  const TRAIL_SAMPLE_STEP = 0.016;/* ~60 Hz ornekleme araligi */
  const MAX_STARDUST = 68;        /* Maksimum aktif yildiz tozu */

  let cometAngle = 0.28 * Math.PI; /* Ilk acilista sag alt on yorungede ("Q" kuyrugu gondermesi) */
  let trailSampleAcc = 0;
  let sparkSpawnAcc = 0;
  const cometTrail = [];
  const cometStardust = [];

  function getOrbitParams() {
    return {
      pitch: 1.12 + myNorm * 0.14 + Math.sin(angleT * 0.28) * 0.08,
      tilt: 0.36 + mxNorm * 0.11 + Math.cos(angleT * 0.21) * 0.05
    };
  }

  function cometPos3D(u, pitch, tilt) {
    const ox = COMET_RX * Math.cos(u);
    const oy = COMET_RY * Math.sin(u);
    const y1 = oy * Math.cos(pitch);
    const z1 = oy * Math.sin(pitch);
    const cT = Math.cos(tilt), sT = Math.sin(tilt);
    return {
      x3: ox * cT - y1 * sT,
      y3: ox * sT + y1 * cT,
      z3: z1
    };
  }

  function seedInitialTrail() {
    cometTrail.length = 0;
    const op = getOrbitParams();
    const steps = 82;
    for (let i = steps; i >= 1; i--) {
      const age = (i / steps) * TRAIL_LIFE;
      const u = cometAngle + age * COMET_SPEED; /* Saat yonunun tersi: iz geride kalir */
      const pt = cometPos3D(u, op.pitch, op.tilt);
      cometTrail.push({ x3: pt.x3, y3: pt.y3, z3: pt.z3, age: age, u: u });
    }
  }
  seedInitialTrail();

  function renderTesseract(now) {
    const ts = typeof now === "number" ? now : performance.now();
    const rawDt = lastFrameTs ? (ts - lastFrameTs) / 1000 : 1 / 60;
    lastFrameTs = ts;
    const dt = Math.min(0.05, Math.max(0.001, rawDt));
    const dtScale = dt * 60;

    const rect = tCanvas.getBoundingClientRect();
    const w = rect.width;
    const h = rect.height;
    if (w < 4 || h < 4) {
      requestAnimationFrame(renderTesseract);
      return;
    }

    const smoothK = 1 - Math.pow(1 - 0.055, dtScale);
    mxNorm += (targetMx - mxNorm) * smoothK;
    myNorm += (targetMy - myNorm) * smoothK;
    angleT += 0.408 * dt;

    const floatY = Math.sin(angleT * 1.15) * 6.5;
    const cx = w * 0.51;
    const cy = h * 0.49 + floatY;
    const baseScale = Math.min(w, h) * 0.176;
    const d3 = 5.8;

    function project3D(x3, y3, z3) {
      const s3 = d3 / (d3 - z3);
      return {
        x: cx + x3 * s3 * baseScale,
        y: cy + y3 * s3 * baseScale,
        s: s3,
        z3: z3
      };
    }

    const aXW = angleT * 0.62;
    const aYW = angleT * 0.38;
    const aXZ = 0.56 + angleT * 0.28 + mxNorm * 0.44;
    const aYZ = 0.36 + Math.sin(angleT * 0.45) * 0.08 + myNorm * 0.34;
    const roll = 0.14;

    const cXW = Math.cos(aXW), sXW = Math.sin(aXW);
    const cYW = Math.cos(aYW), sYW = Math.sin(aYW);
    const cXZ = Math.cos(aXZ), sXZ = Math.sin(aXZ);
    const cYZ = Math.cos(aYZ), sYZ = Math.sin(aYZ);
    const cR = Math.cos(roll), sR = Math.sin(roll);

    const projected = vertices4D.map(function (v) {
      let x = v[0], y = v[1], z = v[2], ww = v[3];
      let nx = x * cXW - ww * sXW;
      let nw = x * sXW + ww * cXW;
      x = nx; ww = nw;

      let ny = y * cYW - ww * sYW;
      nw = y * sYW + ww * cYW;
      y = ny; ww = nw;

      nx = x * cXZ - z * sXZ;
      let nz = x * sXZ + z * cXZ;
      x = nx; z = nz;

      ny = y * cYZ - z * sYZ;
      nz = y * sYZ + z * cYZ;
      y = ny; z = nz;

      const d4 = 4.0;
      const s4 = d4 / (d4 - ww);
      const x3 = x * s4, y3 = y * s4, z3 = z * s4;

      const xr = x3 * cR - y3 * sR;
      const yr = x3 * sR + y3 * cR;

      const s3 = d3 / (d3 - z3);

      return {
        x: cx + xr * s3 * baseScale,
        y: cy + yr * s3 * baseScale,
        x3: xr,
        y3: yr,
        z3: z3,
        depth: ww * 0.48 + z3 * 0.52,
        w: ww,
        s: s3
      };
    });

    /* Kuantum kuyruklu yildiz fizigini guncelle */
    const orbit = getOrbitParams();
    cometAngle -= COMET_SPEED * dt; /* Sol onden sag one -> yukari saga akici 3D yorunge */

    const head3D = cometPos3D(cometAngle, orbit.pitch, orbit.tilt);
    const tangentPt = cometPos3D(cometAngle - 0.04, orbit.pitch, orbit.tilt);
    let tx3 = tangentPt.x3 - head3D.x3;
    let ty3 = tangentPt.y3 - head3D.y3;
    let tz3 = tangentPt.z3 - head3D.z3;
    const tLen = Math.hypot(tx3, ty3, tz3) || 1;
    tx3 /= tLen; ty3 /= tLen; tz3 /= tLen;

    for (let i = cometTrail.length - 1; i >= 0; i--) {
      cometTrail[i].age += dt;
      if (cometTrail[i].age >= TRAIL_LIFE) {
        cometTrail.splice(i, 1);
      }
    }

    trailSampleAcc += dt;
    if (trailSampleAcc >= TRAIL_SAMPLE_STEP) {
      trailSampleAcc -= TRAIL_SAMPLE_STEP;
      cometTrail.push({
        x3: head3D.x3,
        y3: head3D.y3,
        z3: head3D.z3,
        age: 0,
        u: cometAngle
      });
      if (cometTrail.length > 118) cometTrail.shift();
    }

    /* 3D kuantum yildiz tozu parcaciklari (cekirdek ve izin ust kismindan sacilir) */
    sparkSpawnAcc += dt;
    while (sparkSpawnAcc >= 0.024 && cometStardust.length < MAX_STARDUST) {
      sparkSpawnAcc -= 0.024;
      const fromTrail = cometTrail.length > 8 && Math.random() < 0.55;
      const src = fromTrail
        ? cometTrail[cometTrail.length - 1 - Math.floor(Math.random() * Math.min(20, cometTrail.length))]
        : head3D;

      const spread = 0.08 + Math.random() * 0.24;
      const drag = 0.10 + Math.random() * 0.22;
      cometStardust.push({
        x3: src.x3 + (Math.random() - 0.5) * 0.09,
        y3: src.y3 + (Math.random() - 0.5) * 0.09,
        z3: src.z3 + (Math.random() - 0.5) * 0.09,
        vx3: -tx3 * drag + (Math.random() - 0.5) * spread,
        vy3: -ty3 * drag + (Math.random() - 0.5) * spread - 0.03,
        vz3: -tz3 * drag + (Math.random() - 0.5) * spread,
        r: 0.55 + Math.random() * 1.15,
        life: 0,
        decay: 0.58 + Math.random() * 0.52,
        phase: Math.random() * Math.PI * 2,
        isSilver: Math.random() < 0.44
      });
    }

    const dragPow = Math.pow(0.968, dtScale);
    for (let i = cometStardust.length - 1; i >= 0; i--) {
      const p = cometStardust[i];
      p.life += p.decay * dt;
      if (p.life >= 1) {
        cometStardust.splice(i, 1);
        continue;
      }
      p.phase += 4.2 * dt;
      p.x3 += (p.vx3 + Math.cos(p.phase) * 0.04) * dt;
      p.y3 += (p.vy3 + Math.sin(p.phase) * 0.04) * dt;
      p.z3 += p.vz3 * dt;
      p.vx3 *= dragPow;
      p.vy3 *= dragPow;
      p.vz3 *= dragPow;
    }

    /* Ekran projeksiyonlari ve gercek 3D derinlik yardimcilari */
    const trailRender = cometTrail.map(function (pt) {
      const pr = project3D(pt.x3, pt.y3, pt.z3);
      return { x: pr.x, y: pr.y, s: pr.s, z3: pt.z3, t: Math.max(0, 1 - pt.age / TRAIL_LIFE), u: pt.u };
    });
    const headProj = project3D(head3D.x3, head3D.y3, head3D.z3);
    trailRender.push({ x: headProj.x, y: headProj.y, s: headProj.s, z3: head3D.z3, t: 1, u: cometAngle });

    function drawOrbitTrack(layer) {
      const segs = 96;
      const isBack = layer === "back";
      tCtx.save();
      tCtx.lineWidth = 0.85;
      tCtx.beginPath();
      let drawing = false;
      for (let i = 0; i <= segs; i++) {
        const u = (i / segs) * Math.PI * 2;
        const p3 = cometPos3D(u, orbit.pitch, orbit.tilt);
        const match = isBack ? (p3.z3 < 0) : (p3.z3 >= 0);
        if (match) {
          const pr = project3D(p3.x3, p3.y3, p3.z3);
          if (!drawing) {
            tCtx.moveTo(pr.x, pr.y);
            drawing = true;
          } else {
            tCtx.lineTo(pr.x, pr.y);
          }
        } else {
          drawing = false;
        }
      }
      tCtx.strokeStyle = isBack
        ? "rgba(148, 163, 184, 0.045)"
        : "rgba(186, 230, 253, 0.085)";
      tCtx.stroke();
      tCtx.restore();
    }

    function drawCometTrail(layer) {
      if (trailRender.length < 2) return;
      const isBack = layer === "back";

      tCtx.save();
      tCtx.globalCompositeOperation = "lighter";
      tCtx.lineCap = "round";
      tCtx.lineJoin = "round";

      for (let i = 1; i < trailRender.length; i++) {
        const a = trailRender[i - 1];
        const b = trailRender[i];
        const avgZ = (a.z3 + b.z3) * 0.5;
        if (isBack ? avgZ >= 0 : avgZ < 0) continue;

        const t = b.t;
        if (t <= 0.015) continue;

        const zNorm = Math.max(0, Math.min(1, (avgZ + 1.9) / 3.8));
        const depthAlpha = 0.28 + zNorm * 0.72;
        const dScale = b.s;

        /* 1. Genis, cok yumusak plazma halosu (shadowBlur olmadan 60+ FPS) */
        const haloW = (0.6 + Math.pow(t, 1.75) * 13.5) * dScale;
        const haloA = Math.pow(t, 1.8) * 0.14 * depthAlpha;
        tCtx.beginPath();
        tCtx.moveTo(a.x, a.y);
        tCtx.lineTo(b.x, b.y);
        tCtx.lineWidth = haloW;
        tCtx.strokeStyle = "rgba(56, 189, 248," + haloA.toFixed(3) + ")";
        tCtx.stroke();

        /* 2. Orta iyonize kuyruk (gumus #E2E8F0 -> elektrik mavisi #38BDF8) */
        const midW = (0.35 + Math.pow(t, 1.55) * 4.4) * dScale;
        const midA = Math.pow(t, 1.55) * 0.68 * depthAlpha;
        const rC = Math.round(56 + (226 - 56) * Math.pow(t, 1.3));
        const gC = Math.round(189 + (232 - 189) * Math.pow(t, 1.3));
        const bC = Math.round(248 + (240 - 248) * Math.pow(t, 1.3));
        tCtx.beginPath();
        tCtx.moveTo(a.x, a.y);
        tCtx.lineTo(b.x, b.y);
        tCtx.lineWidth = midW;
        tCtx.strokeStyle = "rgba(" + rC + "," + gC + "," + bC + "," + midA.toFixed(3) + ")";
        tCtx.stroke();

        /* 3. Jilet gibi ince beyaz-gumus cekirdek filamenti */
        const coreW = (0.22 + Math.pow(t, 2.1) * 1.75) * dScale;
        const coreA = Math.pow(t, 2.0) * 0.94 * depthAlpha;
        tCtx.beginPath();
        tCtx.moveTo(a.x, a.y);
        tCtx.lineTo(b.x, b.y);
        tCtx.lineWidth = coreW;
        tCtx.strokeStyle = t > 0.62
          ? "rgba(255, 255, 255," + coreA.toFixed(3) + ")"
          : "rgba(226, 232, 240," + (coreA * 0.85).toFixed(3) + ")";
        tCtx.stroke();

        /* 4. Ikinci ince kuantum dalga seridi (akis ve zarafet) */
        if (i > 1 && t < 0.92 && t > 0.08) {
          const dx = b.x - a.x;
          const dy = b.y - a.y;
          const len = Math.hypot(dx, dy) || 1;
          const nx = -dy / len;
          const ny = dx / len;
          const wavePrev = Math.sin(a.u * 7.5 - angleT * 6.5) * (1 - a.t) * 5.2 * a.s;
          const waveCurr = Math.sin(b.u * 7.5 - angleT * 6.5) * (1 - t) * 5.2 * dScale;
          tCtx.beginPath();
          tCtx.moveTo(a.x + nx * wavePrev, a.y + ny * wavePrev);
          tCtx.lineTo(b.x + nx * waveCurr, b.y + ny * waveCurr);
          tCtx.lineWidth = (0.35 + t * 0.9) * dScale;
          tCtx.strokeStyle = "rgba(125, 211, 252," + (Math.pow(t, 1.4) * 0.28 * depthAlpha).toFixed(3) + ")";
          tCtx.stroke();
        }
      }

      tCtx.restore();
    }

    function drawCometStardust(layer) {
      const isBack = layer === "back";
      tCtx.save();
      tCtx.globalCompositeOperation = "lighter";

      for (let i = 0; i < cometStardust.length; i++) {
        const p = cometStardust[i];
        if (isBack ? p.z3 >= 0 : p.z3 < 0) continue;

        const pr = project3D(p.x3, p.y3, p.z3);
        const fadeIn = Math.min(1, p.life / 0.12);
        const fadeOut = Math.pow(1 - p.life, 1.5);
        const zNorm = Math.max(0, Math.min(1, (p.z3 + 1.9) / 3.8));
        const alpha = fadeIn * fadeOut * (0.28 + zNorm * 0.72);
        if (alpha <= 0.01) continue;

        const rad = p.r * pr.s * (0.55 + (1 - p.life) * 0.55);

        /* Yumusak dis kivilcim parlamasi */
        tCtx.beginPath();
        tCtx.arc(pr.x, pr.y, rad * 2.6, 0, Math.PI * 2);
        tCtx.fillStyle = p.isSilver
          ? "rgba(226, 232, 240," + (alpha * 0.22).toFixed(3) + ")"
          : "rgba(56, 189, 248," + (alpha * 0.28).toFixed(3) + ")";
        tCtx.fill();

        /* Net mikroskobik cekirdek */
        tCtx.beginPath();
        tCtx.arc(pr.x, pr.y, rad, 0, Math.PI * 2);
        tCtx.fillStyle = p.isSilver
          ? "rgba(255, 255, 255," + (alpha * 0.92).toFixed(3) + ")"
          : "rgba(186, 230, 253," + (alpha * 0.95).toFixed(3) + ")";
        tCtx.fill();
      }

      tCtx.restore();
    }

    function drawCometHead() {
      const zNorm = Math.max(0, Math.min(1, (headProj.z3 + 1.9) / 3.8));
      const depthAlpha = 0.34 + zNorm * 0.66;
      const sc = headProj.s;

      tCtx.save();
      tCtx.globalCompositeOperation = "lighter";

      /* Dis elektrik mavisi korona */
      const coronaR = 26 * sc;
      const corona = tCtx.createRadialGradient(headProj.x, headProj.y, 0.5, headProj.x, headProj.y, coronaR);
      corona.addColorStop(0, "rgba(255, 255, 255," + (0.92 * depthAlpha).toFixed(3) + ")");
      corona.addColorStop(0.18, "rgba(226, 232, 240," + (0.72 * depthAlpha).toFixed(3) + ")");
      corona.addColorStop(0.42, "rgba(56, 189, 248," + (0.34 * depthAlpha).toFixed(3) + ")");
      corona.addColorStop(1, "rgba(56, 189, 248, 0)");
      tCtx.fillStyle = corona;
      tCtx.beginPath();
      tCtx.arc(headProj.x, headProj.y, coronaR, 0, Math.PI * 2);
      tCtx.fill();

      /* Ince yatay anamorfik isik kirilmasi (onde daha belirgin) */
      const flareW = 24 * sc * (0.45 + zNorm * 0.75);
      const flareGrad = tCtx.createLinearGradient(headProj.x - flareW, headProj.y, headProj.x + flareW, headProj.y);
      flareGrad.addColorStop(0, "rgba(56, 189, 248, 0)");
      flareGrad.addColorStop(0.35, "rgba(186, 230, 253," + (0.28 * depthAlpha).toFixed(3) + ")");
      flareGrad.addColorStop(0.5, "rgba(255, 255, 255," + (0.85 * depthAlpha).toFixed(3) + ")");
      flareGrad.addColorStop(0.65, "rgba(186, 230, 253," + (0.28 * depthAlpha).toFixed(3) + ")");
      flareGrad.addColorStop(1, "rgba(56, 189, 248, 0)");
      tCtx.strokeStyle = flareGrad;
      tCtx.lineWidth = 1.15 * sc;
      tCtx.beginPath();
      tCtx.moveTo(headProj.x - flareW, headProj.y);
      tCtx.lineTo(headProj.x + flareW, headProj.y);
      tCtx.stroke();

      /* Parlak gumus-beyaz cekirdek kure */
      tCtx.fillStyle = "rgba(255, 255, 255," + Math.min(1, 0.98 * (0.48 + zNorm * 0.52)).toFixed(3) + ")";
      tCtx.beginPath();
      tCtx.arc(headProj.x, headProj.y, 2.75 * sc, 0, Math.PI * 2);
      tCtx.fill();

      tCtx.restore();
    }

    tCtx.clearRect(0, 0, w, h);

    /* 1) Kesintisiz ortam isigi */
    const bloomRadius = Math.min(w, h) * 0.43;
    const bloom = tCtx.createRadialGradient(cx, cy, baseScale * 0.15, cx, cy, bloomRadius);
    bloom.addColorStop(0, "rgba(37, 99, 235, 0.24)");
    bloom.addColorStop(0.32, "rgba(56, 189, 248, 0.10)");
    bloom.addColorStop(0.65, "rgba(15, 23, 42, 0.04)");
    bloom.addColorStop(1, "rgba(6, 10, 19, 0)");
    tCtx.fillStyle = bloom;
    tCtx.beginPath();
    tCtx.arc(cx, cy, bloomRadius, 0, Math.PI * 2);
    tCtx.fill();

    /* 2) Boslukta suzulme taban golgesi */
    const shadowY = h * 0.49 + baseScale * 1.66;
    const shadowW = baseScale * 1.24;
    const shadowH = baseScale * 0.24;
    tCtx.save();
    tCtx.translate(cx, shadowY);
    tCtx.scale(shadowW / shadowH, 1);
    const fShadow = tCtx.createRadialGradient(0, 0, 2, 0, 0, shadowH);
    fShadow.addColorStop(0, "rgba(2, 6, 18, 0.62)");
    fShadow.addColorStop(0.55, "rgba(56, 189, 248, 0.05)");
    fShadow.addColorStop(1, "rgba(6, 10, 19, 0)");
    tCtx.fillStyle = fShadow;
    tCtx.beginPath();
    tCtx.arc(0, 0, shadowH, 0, Math.PI * 2);
    tCtx.fill();
    tCtx.restore();

    /* 3) ARKA KATMAN (Tesseract arkasindan gecen yorunge, yildiz tozu, iz ve cekirdek) */
    drawOrbitTrack("back");
    drawCometStardust("back");
    drawCometTrail("back");
    if (headProj.z3 < 0) drawCometHead();

    /* 4) Yari saydam yansimali kup yuzeyleri */
    function drawCubeFaces(offset, isSilverShell) {
      const faces = _CUBE_FACES.map(function (idxs) {
        const pts = idxs.map(function (i) { return projected[i + offset]; });
        const avgDepth = (pts[0].depth + pts[1].depth + pts[2].depth + pts[3].depth) * 0.25;
        return { pts: pts, avgDepth: avgDepth };
      });
      faces.sort(function (a, b) { return a.avgDepth - b.avgDepth; });

      faces.forEach(function (face) {
        const p = face.pts;
        const ax = p[1].x3 - p[0].x3, ay = p[1].y3 - p[0].y3, az = p[1].z3 - p[0].z3;
        const bx = p[2].x3 - p[0].x3, by = p[2].y3 - p[0].y3, bz = p[2].z3 - p[0].z3;
        let nx = ay * bz - az * by;
        let ny = az * bx - ax * bz;
        let nz = ax * by - ay * bx;
        const len = Math.hypot(nx, ny, nz) || 1;
        nx /= len; ny /= len; nz /= len;

        const light = Math.abs(nx * -0.56 + ny * -0.68 + nz * 0.48);
        const fGrad = tCtx.createLinearGradient(p[0].x, p[0].y, p[2].x, p[2].y);

        if (isSilverShell) {
          fGrad.addColorStop(0, "rgba(226, 232, 240," + (0.015 + light * 0.088).toFixed(3) + ")");
          fGrad.addColorStop(0.5, "rgba(15, 23, 42," + (0.035 + light * 0.065).toFixed(3) + ")");
          fGrad.addColorStop(1, "rgba(6, 10, 19," + (0.008 + light * 0.024).toFixed(3) + ")");
        } else {
          fGrad.addColorStop(0, "rgba(56, 189, 248," + (0.026 + light * 0.115).toFixed(3) + ")");
          fGrad.addColorStop(0.52, "rgba(37, 99, 235," + (0.018 + light * 0.075).toFixed(3) + ")");
          fGrad.addColorStop(1, "rgba(15, 23, 42," + (0.01 + light * 0.035).toFixed(3) + ")");
        }

        tCtx.save();
        tCtx.beginPath();
        tCtx.moveTo(p[0].x, p[0].y);
        tCtx.lineTo(p[1].x, p[1].y);
        tCtx.lineTo(p[2].x, p[2].y);
        tCtx.lineTo(p[3].x, p[3].y);
        tCtx.closePath();
        tCtx.fillStyle = fGrad;
        tCtx.fill();
        tCtx.restore();
      });
    }

    let avgW0 = 0, avgW8 = 0;
    for (let i = 0; i < 8; i++) {
      avgW0 += projected[i].depth;
      avgW8 += projected[i + 8].depth;
    }
    if (avgW0 < avgW8) {
      drawCubeFaces(0, false);
      drawCubeFaces(8, true);
    } else {
      drawCubeFaces(8, true);
      drawCubeFaces(0, false);
    }

    /* 5) Derinlik sirali kenarlar + enerji akisi */
    const sortedEdges = edges4D.slice().sort(function (a, b) {
      return (projected[a[0]].depth + projected[a[1]].depth) - (projected[b[0]].depth + projected[b[1]].depth);
    });

    sortedEdges.forEach(function (edge, idx) {
      const p1 = projected[edge[0]];
      const p2 = projected[edge[1]];
      const kind = edge[2];
      const depthNorm = Math.max(0.24, Math.min(1, ((p1.depth + p2.depth) * 0.5 + 2) / 4));

      const grad = tCtx.createLinearGradient(p1.x, p1.y, p2.x, p2.y);
      if (kind === "outer") {
        grad.addColorStop(0, "rgba(248, 250, 252," + (0.30 + depthNorm * 0.62).toFixed(3) + ")");
        grad.addColorStop(0.5, "rgba(148, 163, 184," + (0.38 + depthNorm * 0.50).toFixed(3) + ")");
        grad.addColorStop(1, "rgba(226, 232, 240," + (0.28 + depthNorm * 0.58).toFixed(3) + ")");
        tCtx.lineWidth = 1.6 + depthNorm * 2.4;
      } else if (kind === "inner") {
        grad.addColorStop(0, "rgba(56, 189, 248," + (0.38 + depthNorm * 0.54).toFixed(3) + ")");
        grad.addColorStop(0.5, "rgba(37, 99, 235," + (0.50 + depthNorm * 0.42).toFixed(3) + ")");
        grad.addColorStop(1, "rgba(147, 197, 253," + (0.38 + depthNorm * 0.54).toFixed(3) + ")");
        tCtx.lineWidth = 1.5 + depthNorm * 2.0;
      } else {
        grad.addColorStop(0, "rgba(56, 189, 248," + (0.36 + depthNorm * 0.52).toFixed(3) + ")");
        grad.addColorStop(1, "rgba(226, 232, 240," + (0.28 + depthNorm * 0.52).toFixed(3) + ")");
        tCtx.lineWidth = 1.1 + depthNorm * 1.4;
      }

      tCtx.save();
      tCtx.beginPath();
      tCtx.moveTo(p1.x, p1.y);
      tCtx.lineTo(p2.x, p2.y);
      tCtx.strokeStyle = grad;
      tCtx.lineCap = "round";
      if (kind !== "outer") {
        tCtx.shadowColor = "rgba(56, 189, 248, 0.52)";
        tCtx.shadowBlur = 13 * depthNorm;
      } else {
        tCtx.shadowColor = "rgba(226, 232, 240, 0.28)";
        tCtx.shadowBlur = 7 * depthNorm;
      }
      tCtx.stroke();

      if (kind === "bridge") {
        const u = (angleT * 1.35 + idx * 0.17) % 1;
        const px = p1.x + (p2.x - p1.x) * u;
        const py = p1.y + (p2.y - p1.y) * u;
        tCtx.fillStyle = "rgba(224, 242, 254, 0.9)";
        tCtx.beginPath();
        tCtx.arc(px, py, 1.8 + depthNorm * 1.15, 0, Math.PI * 2);
        tCtx.fill();
      }
      tCtx.restore();
    });

    /* 6) Kose parlama noktalari */
    projected.forEach(function (p) {
      const r = 1.8 + Math.max(0, p.s * 1.65);
      tCtx.save();
      tCtx.beginPath();
      tCtx.arc(p.x, p.y, r, 0, Math.PI * 2);
      tCtx.fillStyle = p.w > 0 ? "#F8FAFC" : "#38BDF8";
      tCtx.shadowColor = p.w > 0 ? "rgba(226, 232, 240, 0.55)" : "rgba(56, 189, 248, 0.85)";
      tCtx.shadowBlur = 10;
      tCtx.fill();
      tCtx.restore();
    });

    /* 7) ON KATMAN (Tesseract onunden gecen yorunge, plazma iz, yildiz tozu ve cekirdek) */
    drawOrbitTrack("front");
    drawCometTrail("front");
    drawCometStardust("front");
    if (headProj.z3 >= 0) drawCometHead();

    requestAnimationFrame(renderTesseract);
  }
  requestAnimationFrame(renderTesseract);

  /* 7. Photon + Wave Hybrid cursor trail */
  const qCanvas = document.getElementById("quantum-trail");
  const qCtx = qCanvas.getContext("2d");

  function resizeTrail() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    qCanvas.width = Math.floor(window.innerWidth * dpr);
    qCanvas.height = Math.floor(window.innerHeight * dpr);
    qCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  resizeTrail();
  window.addEventListener("resize", resizeTrail);

  const spine = [];
  const photons = [];
  let lastX = window.innerWidth * 0.5;
  let lastY = window.innerHeight * 0.5;
  let phase = 0;

  window.addEventListener("pointermove", function (e) {
    const dx = e.clientX - lastX;
    const dy = e.clientY - lastY;
    const speed = Math.hypot(dx, dy);
    lastX = e.clientX;
    lastY = e.clientY;

    spine.push({ x: e.clientX, y: e.clientY, life: 1, nx: speed > 0.1 ? -dy / speed : 0, ny: speed > 0.1 ? dx / speed : 0 });
    if (spine.length > 34) spine.shift();

    const count = Math.min(cardHovered ? 4 : 3, Math.floor(speed / 12));
    for (let i = 0; i < count; i++) {
      const spread = (Math.random() - 0.5) * (cardHovered ? 2.4 : 1.7);
      photons.push({
        x: e.clientX + (Math.random() - 0.5) * 6,
        y: e.clientY + (Math.random() - 0.5) * 6,
        vx: -dx * 0.08 + spread,
        vy: -dy * 0.08 + (Math.random() - 0.5) * 1.7,
        r: 1.0 + Math.random() * (cardHovered ? 2.3 : 1.6),
        life: 1
      });
    }
    if (photons.length > 90) photons.splice(0, photons.length - 90);
  }, { passive: true });

  function renderTrail() {
    qCtx.clearRect(0, 0, window.innerWidth, window.innerHeight);
    phase += 0.14;

    if (spine.length > 2) {
      qCtx.save();
      for (let i = 1; i < spine.length; i++) {
        const a = spine[i - 1];
        const b = spine[i];
        const t = i / spine.length;
        const alpha = b.life * t * (cardHovered ? 0.44 : 0.30);
        const waveAmp = (1 - t) * 7.5;
        const offA = Math.sin(phase + i * 0.55) * waveAmp;
        const offB = Math.sin(phase + (i + 1) * 0.55) * waveAmp;

        qCtx.beginPath();
        qCtx.moveTo(a.x + a.nx * offA, a.y + a.ny * offA);
        qCtx.lineTo(b.x + b.nx * offB, b.y + b.ny * offB);
        qCtx.strokeStyle = i % 2 === 0
          ? "rgba(56, 189, 248," + alpha.toFixed(3) + ")"
          : "rgba(226, 232, 240," + (alpha * 0.78).toFixed(3) + ")";
        qCtx.lineWidth = Math.max(0.6, t * (cardHovered ? 4.2 : 3.0));
        qCtx.lineCap = "round";
        qCtx.stroke();
      }
      qCtx.restore();
    }

    for (let i = spine.length - 1; i >= 0; i--) {
      spine[i].life -= 0.036;
      if (spine[i].life <= 0) spine.splice(i, 1);
    }

    for (let i = photons.length - 1; i >= 0; i--) {
      const p = photons[i];
      p.x += p.vx;
      p.y += p.vy;
      p.vx *= 0.94;
      p.vy *= 0.94;
      p.life -= 0.026;
      if (p.life <= 0) {
        photons.splice(i, 1);
        continue;
      }
      qCtx.save();
      qCtx.beginPath();
      qCtx.arc(p.x, p.y, p.r * p.life, 0, Math.PI * 2);
      qCtx.fillStyle = "rgba(186, 230, 253," + (p.life * 0.75).toFixed(3) + ")";
      qCtx.shadowColor = "rgba(56, 189, 248, 0.85)";
      qCtx.shadowBlur = 8;
      qCtx.fill();
      qCtx.restore();
    }

    requestAnimationFrame(renderTrail);
  }
  requestAnimationFrame(renderTrail);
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


def render_showcase(projects: list[dict]) -> None:
    """Renders the full-viewport 4TH QUBE landing showcase inside Streamlit."""
    logo_url = _load_logo_data_uri()
    html = (
        HTML_TEMPLATE
        .replace("__PROJECTS_JSON__", json.dumps(projects, ensure_ascii=False))
        .replace("__LOGO_URL__", logo_url)
    )
    components.html(html, height=900, scrolling=False)
