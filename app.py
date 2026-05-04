import streamlit as st

st.set_page_config(
    page_title="Akash Paul P | AI/ML Portfolio",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@700;800&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"] {
    background: #f8f9fb;
    color: #1a1a2e;
    font-family: 'Inter', sans-serif;
}
[data-testid="stAppViewContainer"] { padding: 0; }
[data-testid="stHeader"] { display: none; }
.block-container { padding: 0 !important; max-width: 100% !important; }

/* NAV */
.navbar {
    background: #ffffff;
    border-bottom: 1px solid #e8eaf0;
    padding: 18px 8vw;
    display: flex;
    justify-content: space-between;
    align-items: center;
    position: sticky;
    top: 0;
    z-index: 100;
    box-shadow: 0 1px 12px rgba(0,0,0,0.06);
}
.nav-logo {
    font-family: 'Playfair Display', serif;
    font-size: 1.4rem;
    font-weight: 800;
    color: #1a1a2e;
    letter-spacing: -0.02em;
}
.nav-logo span { color: #2563eb; }
.nav-links { display: flex; gap: 32px; }
.nav-links a {
    font-size: 0.85rem;
    font-weight: 500;
    color: #64748b;
    text-decoration: none;
    letter-spacing: 0.02em;
    transition: color 0.2s;
}
.nav-links a:hover { color: #2563eb; }

/* HERO */
.hero {
    background: linear-gradient(135deg, #ffffff 0%, #f0f4ff 100%);
    padding: 100px 8vw 80px;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    border-bottom: 1px solid #e8eaf0;
    position: relative;
    overflow: hidden;
}
.hero::after {
    content: '';
    position: absolute;
    right: -100px;
    top: -100px;
    width: 500px;
    height: 500px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(37,99,235,0.06) 0%, transparent 70%);
    pointer-events: none;
}
.hero-badge {
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #2563eb;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    padding: 6px 16px;
    border-radius: 100px;
    margin-bottom: 28px;
    display: inline-block;
}
.hero-name {
    font-family: 'Playfair Display', serif;
    font-size: clamp(3rem, 7vw, 6rem);
    font-weight: 800;
    line-height: 1.05;
    color: #0f172a;
    letter-spacing: -0.03em;
    margin-bottom: 20px;
}
.hero-name span { color: #2563eb; }
.hero-tagline {
    font-size: clamp(1rem, 1.8vw, 1.2rem);
    color: #475569;
    line-height: 1.7;
    max-width: 620px;
    margin-bottom: 40px;
    font-weight: 400;
}
.hero-cta { display: flex; gap: 14px; flex-wrap: wrap; margin-bottom: 64px; }
.btn-primary {
    background: #2563eb;
    color: #ffffff;
    font-size: 0.9rem;
    font-weight: 600;
    padding: 13px 30px;
    border-radius: 8px;
    text-decoration: none;
    display: inline-block;
    box-shadow: 0 4px 14px rgba(37,99,235,0.3);
    transition: background 0.2s;
}
.btn-primary:hover { background: #1d4ed8; }
.btn-outline {
    background: #ffffff;
    color: #374151;
    font-size: 0.9rem;
    font-weight: 600;
    padding: 13px 30px;
    border-radius: 8px;
    border: 1.5px solid #d1d5db;
    text-decoration: none;
    display: inline-block;
}
.hero-stats { display: flex; gap: 48px; flex-wrap: wrap; }
.stat-item { text-align: left; }
.stat-num {
    font-family: 'Playfair Display', serif;
    font-size: 2.4rem;
    font-weight: 800;
    color: #2563eb;
    line-height: 1;
}
.stat-label {
    font-size: 0.8rem;
    color: #94a3b8;
    font-weight: 500;
    margin-top: 4px;
    letter-spacing: 0.04em;
}

/* SECTION */
.section { padding: 90px 8vw; }
.section.alt-bg { background: #ffffff; border-top: 1px solid #e8eaf0; border-bottom: 1px solid #e8eaf0; }
.section-pill {
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #2563eb;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 5px 14px;
    border-radius: 100px;
    display: inline-block;
    margin-bottom: 16px;
}
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(2rem, 4vw, 3rem);
    font-weight: 800;
    color: #0f172a;
    letter-spacing: -0.02em;
    margin-bottom: 56px;
    line-height: 1.15;
}

/* PROJECT CARDS */
.projects-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 24px; }
.project-card {
    background: #ffffff;
    border: 1.5px solid #e8eaf0;
    border-radius: 16px;
    padding: 36px;
    transition: box-shadow 0.25s, border-color 0.25s, transform 0.2s;
    display: flex;
    flex-direction: column;
}
.project-card:hover {
    box-shadow: 0 12px 40px rgba(37,99,235,0.10);
    border-color: #bfdbfe;
    transform: translateY(-3px);
}
.project-card-top { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 20px; }
.project-num {
    font-family: 'Playfair Display', serif;
    font-size: 2.5rem;
    font-weight: 800;
    color: #eff6ff;
    line-height: 1;
}
.project-badge {
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #2563eb;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    padding: 4px 10px;
    border-radius: 100px;
}
.project-badge.featured { background: #fef3c7; border-color: #fcd34d; color: #92400e; }
.project-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 12px;
    line-height: 1.3;
}
.project-desc { font-size: 0.88rem; color: #64748b; line-height: 1.75; margin-bottom: 24px; flex-grow: 1; }
.project-tags { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 24px; }
.tag {
    font-size: 0.72rem;
    font-weight: 500;
    background: #f1f5f9;
    color: #475569;
    padding: 4px 12px;
    border-radius: 100px;
    border: 1px solid #e2e8f0;
}
.project-link {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #0f172a;
    color: #ffffff;
    font-size: 0.82rem;
    font-weight: 600;
    padding: 10px 20px;
    border-radius: 8px;
    text-decoration: none;
    width: fit-content;
    transition: background 0.2s;
}
.project-link:hover { background: #2563eb; }
.project-link svg { width: 15px; height: 15px; fill: currentColor; }

/* SKILLS */
.skills-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(270px, 1fr)); gap: 20px; }
.skill-group {
    background: #ffffff;
    border: 1.5px solid #e8eaf0;
    border-radius: 14px;
    padding: 28px;
    transition: box-shadow 0.2s;
}
.skill-group:hover { box-shadow: 0 6px 24px rgba(0,0,0,0.06); }
.skill-group-header { display: flex; align-items: center; gap: 10px; margin-bottom: 20px; padding-bottom: 16px; border-bottom: 1px solid #f1f5f9; }
.skill-icon { font-size: 1.3rem; }
.skill-group-title { font-size: 0.82rem; font-weight: 700; color: #0f172a; letter-spacing: 0.05em; text-transform: uppercase; }
.skill-item {
    font-size: 0.88rem;
    color: #475569;
    padding: 7px 0;
    border-bottom: 1px solid #f8f9fb;
    display: flex;
    align-items: center;
    gap: 10px;
    font-weight: 400;
}
.skill-item:last-child { border-bottom: none; }
.skill-dot { width: 6px; height: 6px; border-radius: 50%; background: #2563eb; flex-shrink: 0; }

/* EXPERIENCE */
.exp-card {
    background: #ffffff;
    border: 1.5px solid #e8eaf0;
    border-radius: 16px;
    padding: 40px;
    display: grid;
    grid-template-columns: 220px 1fr;
    gap: 48px;
}
.exp-date {
    font-size: 0.82rem;
    font-weight: 600;
    color: #2563eb;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    padding: 6px 14px;
    border-radius: 100px;
    display: inline-block;
    margin-bottom: 10px;
    width: fit-content;
}
.exp-company { font-size: 0.82rem; color: #94a3b8; font-weight: 500; letter-spacing: 0.04em; }
.exp-role { font-family: 'Playfair Display', serif; font-size: 1.5rem; font-weight: 700; color: #0f172a; margin-bottom: 20px; }
.exp-points { list-style: none; }
.exp-points li {
    font-size: 0.9rem;
    color: #475569;
    line-height: 1.75;
    padding: 6px 0 6px 22px;
    position: relative;
    border-bottom: 1px solid #f8f9fb;
}
.exp-points li:last-child { border-bottom: none; }
.exp-points li::before { content: '▸'; position: absolute; left: 0; color: #2563eb; font-size: 0.75rem; top: 9px; }

/* EDUCATION & CERTS */
.edu-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
.edu-card {
    background: #ffffff;
    border: 1.5px solid #e8eaf0;
    border-radius: 14px;
    padding: 32px;
    display: flex;
    align-items: flex-start;
    gap: 20px;
}
.edu-icon { font-size: 2rem; flex-shrink: 0; }
.edu-degree { font-size: 1rem; font-weight: 700; color: #0f172a; margin-bottom: 4px; }
.edu-school { font-size: 0.85rem; color: #64748b; margin-bottom: 6px; }
.edu-year {
    font-size: 0.75rem;
    font-weight: 600;
    color: #2563eb;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    padding: 3px 10px;
    border-radius: 100px;
    display: inline-block;
}

/* CONTACT */
.contact-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 20px; }
.contact-card {
    background: #ffffff;
    border: 1.5px solid #e8eaf0;
    border-radius: 14px;
    padding: 28px 32px;
    display: flex;
    align-items: center;
    gap: 18px;
    transition: box-shadow 0.2s, border-color 0.2s;
}
.contact-card:hover { box-shadow: 0 6px 24px rgba(37,99,235,0.08); border-color: #bfdbfe; }
.contact-icon-wrap {
    width: 48px; height: 48px;
    background: #eff6ff;
    border-radius: 12px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.3rem;
    flex-shrink: 0;
}
.contact-label { font-size: 0.72rem; font-weight: 600; color: #94a3b8; letter-spacing: 0.08em; text-transform: uppercase; margin-bottom: 4px; }
.contact-value { font-size: 0.92rem; font-weight: 600; color: #0f172a; }
.contact-value a { color: #2563eb; text-decoration: none; }

/* FOOTER */
.footer {
    background: #0f172a;
    padding: 48px 8vw;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 16px;
}
.footer-logo { font-family: 'Playfair Display', serif; font-size: 1.3rem; font-weight: 800; color: #ffffff; }
.footer-logo span { color: #60a5fa; }
.footer-copy { font-size: 0.8rem; color: #64748b; }
.footer-links { display: flex; gap: 20px; }
.footer-links a { font-size: 0.82rem; color: #94a3b8; text-decoration: none; font-weight: 500; }
.footer-links a:hover { color: #60a5fa; }
</style>
"""

navbar = """
<div class="navbar">
<div class="nav-logo">Akash<span>.</span></div>
<div class="nav-links">
<a href="#projects">Projects</a>
<a href="#skills">Skills</a>
<a href="#experience">Experience</a>
<a href="#contact">Contact</a>
</div>
</div>
"""

hero = """
<div class="hero">
<div class="hero-badge">🚀 Open to AI/ML · Data Science · NLP Roles</div>
<div class="hero-name">Akash Paul <span>P</span></div>
<div class="hero-tagline">AI/ML Engineer and 2025 CS graduate building intelligent systems with LLMs, deep learning, and NLP — from RAG pipelines to real-time computer vision.</div>
<div class="hero-cta">
<a class="btn-primary" href="mailto:akashpaulp21@gmail.com">✉ Get in Touch</a>
<a class="btn-outline" href="https://github.com/Akashi21-hub" target="_blank">⌥ GitHub</a>
<a class="btn-outline" href="https://linkedin.com/in/akash-paul-b89223374" target="_blank">in LinkedIn</a>
</div>
<div class="hero-stats">
<div class="stat-item"><div class="stat-num">4+</div><div class="stat-label">Projects Built</div></div>
<div class="stat-item"><div class="stat-num">10mo</div><div class="stat-label">Internship Exp.</div></div>
<div class="stat-item"><div class="stat-num">2</div><div class="stat-label">Certifications</div></div>
<div class="stat-item"><div class="stat-num">15+</div><div class="stat-label">Tools & Frameworks</div></div>
</div>
</div>
"""

projects = """
<div class="section" id="projects">
<div class="section-pill">Selected Work</div>
<div class="section-title">Featured Projects</div>
<div class="projects-grid">

<div class="project-card">
<div class="project-card-top">
<div class="project-num">01</div>
<div class="project-badge featured">⭐ Featured</div>
</div>
<div class="project-title">Assistive Vision System for Visually Impaired</div>
<div class="project-desc">A real-time assistive system combining YOLOv8 object detection and MiDaS depth estimation to generate spatial descriptions, delivered via text-to-speech. Bridges perception gaps for visually impaired users through integrated CV + NLP pipelines.</div>
<div class="project-tags">
<span class="tag">YOLOv8</span><span class="tag">MiDaS</span><span class="tag">OpenCV</span><span class="tag">CNN</span><span class="tag">Text-to-Speech</span><span class="tag">NLP</span>
</div>
<a class="project-link" href="https://github.com/Akashi21-hub/assistive-vision-system" target="_blank">
<svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
View on GitHub
</a>
</div>

<div class="project-card">
<div class="project-card-top">
<div class="project-num">02</div>
<div class="project-badge featured">⭐ Featured</div>
</div>
<div class="project-title">AI vs Human Content Detection</div>
<div class="project-desc">Multi-algorithm NLP classifier distinguishing AI-generated from human-written text using TF-IDF with five ML models (LR, Naive Bayes, SVM, RF, KNN). Features EDA-driven feature selection and a real-time Gradio inference interface.</div>
<div class="project-tags">
<span class="tag">TF-IDF</span><span class="tag">SVM</span><span class="tag">Random Forest</span><span class="tag">Gradio</span><span class="tag">Scikit-learn</span><span class="tag">EDA</span>
</div>
<a class="project-link" href="https://github.com/Akashi21-hub/ML-project" target="_blank">
<svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
View on GitHub
</a>
</div>

<div class="project-card">
<div class="project-card-top">
<div class="project-num">03</div>
<div class="project-badge">Conversational AI</div>
</div>
<div class="project-title">AI-Based Conversational Chatbot</div>
<div class="project-desc">Transformer-based conversational AI using Hugging Face DistilGPT-2 with custom prompt engineering and generation parameter tuning. Evaluated on relevance, coherence, and fluency metrics aligned with LLM fine-tuning principles.</div>
<div class="project-tags">
<span class="tag">DistilGPT-2</span><span class="tag">Hugging Face</span><span class="tag">AutoTokenizer</span><span class="tag">Prompt Engineering</span><span class="tag">NLP</span>
</div>
<a class="project-link" href="https://github.com/Akashi21-hub/AI-Chatbot" target="_blank">
<svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
View on GitHub
</a>
</div>

<div class="project-card">
<div class="project-card-top">
<div class="project-num">04</div>
<div class="project-badge">Security · OOP</div>
</div>
<div class="project-title">Home Security & Elderly Care System</div>
<div class="project-desc">Python-based system with Admin, User, and Doctor modules. Uses face recognition to detect unknown visitors and sends email alerts. Includes doctor consultation and prescription features for elderly care — built with modular OOP architecture.</div>
<div class="project-tags">
<span class="tag">Python</span><span class="tag">Face Recognition</span><span class="tag">OOP</span><span class="tag">OpenCV</span><span class="tag">Email Alerts</span>
</div>
<a class="project-link" href="https://github.com/Akashi21-hub/Hom_sec_Project" target="_blank">
<svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
View on GitHub
</a>
</div>

</div>
</div>
"""

skills = """
<div class="section alt-bg" id="skills">
<div class="section-pill">Technical Stack</div>
<div class="section-title">Skills & Expertise</div>
<div class="skills-grid">
<div class="skill-group">
<div class="skill-group-header"><div class="skill-icon">🤖</div><div class="skill-group-title">LLMs & Generative AI</div></div>
<div class="skill-item"><span class="skill-dot"></span>Hugging Face Transformers</div>
<div class="skill-item"><span class="skill-dot"></span>Prompt Engineering</div>
<div class="skill-item"><span class="skill-dot"></span>DistilGPT-2, AutoTokenizer</div>
<div class="skill-item"><span class="skill-dot"></span>RAG Pipeline Design</div>
<div class="skill-item"><span class="skill-dot"></span>TF-IDF</div>
</div>
<div class="skill-group">
<div class="skill-group-header"><div class="skill-icon">🧠</div><div class="skill-group-title">Deep Learning</div></div>
<div class="skill-item"><span class="skill-dot"></span>TensorFlow & Keras</div>
<div class="skill-item"><span class="skill-dot"></span>PyTorch (basic)</div>
<div class="skill-item"><span class="skill-dot"></span>CNN, YOLOv8</div>
<div class="skill-item"><span class="skill-dot"></span>Model Evaluation & Optimization</div>
<div class="skill-item"><span class="skill-dot"></span>Hyperparameter Tuning</div>
</div>
<div class="skill-group">
<div class="skill-group-header"><div class="skill-icon">📊</div><div class="skill-group-title">Machine Learning & NLP</div></div>
<div class="skill-item"><span class="skill-dot"></span>Scikit-learn</div>
<div class="skill-item"><span class="skill-dot"></span>Text Classification, NER</div>
<div class="skill-item"><span class="skill-dot"></span>Sentiment Analysis</div>
<div class="skill-item"><span class="skill-dot"></span>Feature Engineering</div>
<div class="skill-item"><span class="skill-dot"></span>Supervised & Unsupervised Learning</div>
</div>
<div class="skill-group">
<div class="skill-group-header"><div class="skill-icon">🔧</div><div class="skill-group-title">Data Engineering</div></div>
<div class="skill-item"><span class="skill-dot"></span>ETL Pipelines</div>
<div class="skill-item"><span class="skill-dot"></span>EDA, Data Preprocessing</div>
<div class="skill-item"><span class="skill-dot"></span>Pandas, NumPy</div>
<div class="skill-item"><span class="skill-dot"></span>SQL, MySQL</div>
<div class="skill-item"><span class="skill-dot"></span>Statistical Modelling</div>
</div>
<div class="skill-group">
<div class="skill-group-header"><div class="skill-icon">📈</div><div class="skill-group-title">Visualization & Tools</div></div>
<div class="skill-item"><span class="skill-dot"></span>Tableau, Power BI</div>
<div class="skill-item"><span class="skill-dot"></span>Matplotlib, Seaborn</div>
<div class="skill-item"><span class="skill-dot"></span>Gradio, OpenCV</div>
<div class="skill-item"><span class="skill-dot"></span>FastAPI-ready architectures</div>
<div class="skill-item"><span class="skill-dot"></span>Jira / Agile</div>
</div>
<div class="skill-group">
<div class="skill-group-header"><div class="skill-icon">💻</div><div class="skill-group-title">Programming</div></div>
<div class="skill-item"><span class="skill-dot"></span>Python</div>
<div class="skill-item"><span class="skill-dot"></span>R</div>
<div class="skill-item"><span class="skill-dot"></span>OOP</div>
<div class="skill-item"><span class="skill-dot"></span>Data Structures & Algorithms</div>
<div class="skill-item"><span class="skill-dot"></span>SQL</div>
</div>
</div>
</div>
"""

experience = """
<div class="section" id="experience">
<div class="section-pill">Experience</div>
<div class="section-title">Work History</div>
<div class="exp-card">
<div>
<div class="exp-date">Jun 2025 – Apr 2026</div>
<div class="exp-company">Techolas Technologies</div>
</div>
<div>
<div class="exp-role">Data Science Intern</div>
<ul class="exp-points">
<li>Developed and deployed end-to-end deep learning and LLM apps using TensorFlow, Keras, and Hugging Face Transformers with model performance optimization.</li>
<li>Built NLP pipelines including text classification, prompt engineering workflows, and conversational AI systems with prompt tuning.</li>
<li>Designed and implemented ETL and data preprocessing pipelines using Python (Pandas, NumPy) for high-quality ML model inputs.</li>
<li>Conducted model evaluation using statistical analysis and comparative benchmarking; collaborated cross-functionally in Agile sprints via Jira.</li>
<li>Created interactive data visualizations and dashboards using Matplotlib, Seaborn, Tableau, and Power BI for data-driven decision making.</li>
</ul>
</div>
</div>
</div>
"""

education = """
<div class="section alt-bg">
<div class="section-pill">Credentials</div>
<div class="section-title">Education & Certifications</div>
<div class="edu-grid">
<div class="edu-card">
<div class="edu-icon">🎓</div>
<div>
<div class="edu-degree">B.Sc. Computer Science</div>
<div class="edu-school">Indira Gandhi College of Arts & Science, Kothamangalam</div>
<div class="edu-year">2022 – 2025</div>
</div>
</div>
<div class="edu-card">
<div class="edu-icon">🏅</div>
<div>
<div class="edu-degree">Certification in Data Science</div>
<div class="edu-school">Techolas Technologies</div>
<div class="edu-year">2026</div>
</div>
</div>
<div class="edu-card">
<div class="edu-icon">🏅</div>
<div>
<div class="edu-degree">Certification in AI and ML</div>
<div class="edu-school">Global India Techno Hub</div>
<div class="edu-year">2023</div>
</div>
</div>
</div>
</div>
"""

contact = """
<div class="section" id="contact">
<div class="section-pill">Let's Connect</div>
<div class="section-title">Open to Opportunities</div>
<div class="contact-grid">
<div class="contact-card">
<div class="contact-icon-wrap">✉️</div>
<div><div class="contact-label">Email</div><div class="contact-value"><a href="mailto:akashpaulp21@gmail.com">akashpaulp21@gmail.com</a></div></div>
</div>
<div class="contact-card">
<div class="contact-icon-wrap">📞</div>
<div><div class="contact-label">Phone</div><div class="contact-value">+91 8592041670</div></div>
</div>
<div class="contact-card">
<div class="contact-icon-wrap">💼</div>
<div><div class="contact-label">LinkedIn</div><div class="contact-value"><a href="https://linkedin.com/in/akash-paul-b89223374" target="_blank">akash-paul-b89223374</a></div></div>
</div>
<div class="contact-card">
<div class="contact-icon-wrap">🐙</div>
<div><div class="contact-label">GitHub</div><div class="contact-value"><a href="https://github.com/Akashi21-hub" target="_blank">Akashi21-hub</a></div></div>
</div>
</div>
</div>
"""

footer = """
<div class="footer">
<div class="footer-logo">Akash<span>.</span></div>
<div class="footer-copy">© 2025 Akash Paul P · Thrissur, Kerala, India · Built with Python & Streamlit</div>
<div class="footer-links">
<a href="https://github.com/Akashi21-hub" target="_blank">GitHub</a>
<a href="https://linkedin.com/in/akash-paul-b89223374" target="_blank">LinkedIn</a>
<a href="mailto:akashpaulp21@gmail.com">Email</a>
</div>
</div>
"""

st.markdown(css, unsafe_allow_html=True)
st.markdown(navbar, unsafe_allow_html=True)
st.markdown(hero, unsafe_allow_html=True)
st.markdown(projects, unsafe_allow_html=True)
st.markdown(skills, unsafe_allow_html=True)
st.markdown(experience, unsafe_allow_html=True)
st.markdown(education, unsafe_allow_html=True)
st.markdown(contact, unsafe_allow_html=True)
st.markdown(footer, unsafe_allow_html=True)
