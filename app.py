import html
import streamlit as st
from cv_reader import read_cv
from skills_analyzer import analyze_skills
from db import init_db, save_analysis, get_history

st.set_page_config(page_title="Masar | مسار", page_icon="🧭", layout="centered")
init_db()

GITHUB_URL = "https://github.com/sadeenothman3-sketch"
LINKEDIN_URL = "https://www.linkedin.com/in/sadeen-othman"  # حطي رابط لينكدإن تبعك هون

# ========== النصوص بلغتين ==========
T = {
    "en": {
        "title": "Masar",
        "tagline": "Your AI career companion, from campus to your dream job",
        "badges": ["🤖 AI-powered", "🌍 Arabic & English", "🔒 Your CV stays private"],
        "lang_btn": "العربية",
        "how_title": "How it works",
        "how": [
            ("📄", "Share your profile", "Upload your CV or describe your skills"),
            ("🎯", "Pick your goal", "Tell Masar your dream job"),
            ("🧭", "Get your path", "Strengths, gaps, and a clear plan"),
        ],
        "form_title": "Start your analysis",
        "job": "🎯 What's your dream job?",
        "job_ph": "e.g. Junior AI Engineer",
        "source": "How would you like to share your profile?",
        "upload": "📄 Upload my CV (PDF)",
        "write": "✍️ Describe my skills",
        "uploader": "Upload your CV",
        "profile_ph": "Your major, skills, courses, projects...",
        "analyze": "✨ Analyze my path",
        "need_input": "Please add your dream job and your CV or skills first.",
        "loading": "Masar is analyzing your path...",
        "error": "Masar is a bit busy right now. Please try again in a minute.",
        "score": "Match score",
        "hint_high": "Strong match! You're very close.",
        "hint_mid": "Good base, with a few skills to build.",
        "hint_low": "Big room to grow. Let's plan it together.",
        "summary": "Summary",
        "tab_strong": "💪 Strengths",
        "tab_gaps": "🧩 Skills to build",
        "tab_projects": "🚀 Projects",
        "tab_plan": "👣 Action plan",
        "why": "Why it matters",
        "how_learn": "How to learn",
        "download": "⬇️ Download report",
        "history": "📜 Past analyses",
        "no_history": "No analyses yet",
        "footer": "Built with ❤️ by",
        "name": "Sadeen Othman",
    },
    "ar": {
        "title": "مسار",
        "tagline": "رفيقك الذكي من الجامعة إلى وظيفة أحلامك",
        "badges": ["🤖 مدعوم بالذكاء الاصطناعي", "🌍 عربي وإنجليزي", "🔒 سيرتك الذاتية تبقى خاصة"],
        "lang_btn": "English",
        "how_title": "كيف يعمل مسار؟",
        "how": [
            ("📄", "شارك معلوماتك", "ارفع سيرتك الذاتية أو اكتب مهاراتك"),
            ("🎯", "حدد هدفك", "أخبر مسار بوظيفة أحلامك"),
            ("🧭", "احصل على مسارك", "نقاط قوتك، الفجوات، وخطة واضحة"),
        ],
        "form_title": "ابدأ التحليل",
        "job": "🎯 ما هي وظيفة أحلامك؟",
        "job_ph": "مثلاً: مهندس ذكاء اصطناعي مبتدئ",
        "source": "كيف تود مشاركة معلوماتك؟",
        "upload": "📄 ارفع سيرتي الذاتية (PDF)",
        "write": "✍️ اكتب مهاراتي",
        "uploader": "ارفع سيرتك الذاتية",
        "profile_ph": "تخصصك، مهاراتك، دوراتك، مشاريعك...",
        "analyze": "✨ حلّل مساري",
        "need_input": "يرجى إضافة وظيفة أحلامك والسيرة الذاتية أو مهاراتك أولاً.",
        "loading": "مسار يحلل مسارك الآن...",
        "error": "مسار مشغول قليلاً، حاول مجدداً بعد دقيقة.",
        "score": "نسبة التطابق",
        "hint_high": "تطابق قوي! أنت قريب جداً.",
        "hint_mid": "أساس جيد، مع بعض المهارات لتطويرها.",
        "hint_low": "مساحة كبيرة للنمو، لنخطط لها معاً.",
        "summary": "الملخص",
        "tab_strong": "💪 نقاط القوة",
        "tab_gaps": "🧩 مهارات لتطويرها",
        "tab_projects": "🚀 مشاريع",
        "tab_plan": "👣 خطة العمل",
        "why": "لماذا هي مهمة",
        "how_learn": "كيف تتعلمها",
        "download": "⬇️ حمّل التقرير",
        "history": "📜 تحليلاتك السابقة",
        "no_history": "لا توجد تحليلات بعد",
        "footer": "صُنع بـ ❤️ بواسطة",
        "name": "سدين عثمان",
    },
}

# ========== اللغة ==========
if "lang" not in st.session_state:
    st.session_state.lang = "en"
lang = st.session_state.lang
t = T[lang]
direction = "rtl" if lang == "ar" else "ltr"

# ========== التصميم ==========
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap');
html, body, p, label, input, textarea, button, h1, h2, h3, li, div, span {font-family:'Tajawal',sans-serif !important;}
[data-testid="stToolbar"], footer {display:none !important;}
[data-testid="stHeader"] {background:transparent;}
.block-container {padding-top:1.5rem; max-width:780px;}
@keyframes bgmove {0%{background-position:0% 50%} 50%{background-position:100% 50%} 100%{background-position:0% 50%}}
@keyframes fadeUp {from{opacity:0; transform:translateY(14px)} to{opacity:1; transform:none}}
@keyframes ringfill {from{stroke-dashoffset:var(--c)}}
@keyframes grow {from{width:0}}
.fade {animation:fadeUp .6s ease both;}
.hero {text-align:center; padding:2.4rem 1.2rem 2rem; border-radius:28px; background:linear-gradient(120deg,#E3F2EE,#FDEFE3,#EEF1FA,#E3F2EE); background-size:300% 300%; animation:bgmove 14s ease infinite; box-shadow:0 10px 30px rgba(46,58,58,.07); margin-bottom:1.6rem;}
.logo {font-size:2.6rem; width:76px; height:76px; line-height:76px; margin:0 auto .6rem; border-radius:22px; background:#fff; box-shadow:0 6px 18px rgba(42,157,143,.18);}
.brand {font-size:3.2rem; font-weight:800; line-height:1.15; background:linear-gradient(90deg,#2A9D8F,#E76F51); -webkit-background-clip:text; background-clip:text; -webkit-text-fill-color:transparent;}
.tag {color:#5B6B6B; font-size:1.12rem; margin:.5rem 0 1rem;}
.badge {display:inline-block; background:rgba(255,255,255,.8); border:1px solid #EADFD2; color:#2E3A3A; padding:.35rem .85rem; border-radius:999px; margin:.2rem; font-size:.9rem; font-weight:500;}
.section-title {font-size:1.35rem; font-weight:800; color:#2E3A3A; margin:1.4rem 0 .8rem;}
.steps {display:flex; gap:.8rem; flex-wrap:wrap;}
.step {flex:1 1 200px; background:#fff; border:1px solid #F0E9DF; border-radius:20px; padding:1.1rem; text-align:center; box-shadow:0 4px 14px rgba(46,58,58,.05); transition:transform .25s;}
.step:hover {transform:translateY(-4px);}
.step .ic {font-size:1.8rem;}
.step b {display:block; margin:.3rem 0; color:#2E3A3A;}
.step span {color:#6B7A7A; font-size:.92rem;}
.st-key-form {background:#fff; border:1px solid #F0E9DF; border-radius:22px; padding:1.4rem; box-shadow:0 6px 20px rgba(46,58,58,.06);}
.stButton button[kind="primary"] {background:linear-gradient(90deg,#2A9D8F 0%,#E76F51 100%); color:#fff !important; border:none; border-radius:999px; padding:.75rem 2.2rem; font-weight:800; font-size:1.08rem; box-shadow:0 8px 20px rgba(231,111,81,.28); transition:all .25s ease;}
.stButton button[kind="primary"]:hover {transform:translateY(-2px); box-shadow:0 12px 26px rgba(42,157,143,.35);}
.stButton button[kind="secondary"], .stDownloadButton button {border-radius:999px; border:1.5px solid #2A9D8F; color:#2A9D8F; background:#fff; font-weight:700; transition:all .25s ease;}
.stButton button[kind="secondary"]:hover, .stDownloadButton button:hover {background:#2A9D8F; color:#fff;}
.card {background:#fff; border-radius:22px; padding:1.3rem 1.5rem; margin:.8rem 0; border:1px solid #F0E9DF; box-shadow:0 4px 14px rgba(46,58,58,.06);}
.ring-wrap {text-align:center;}
.ring {animation:ringfill 1.4s ease-out both;}
.ring-label {color:#5B6B6B; font-weight:700; margin-top:.2rem;}
.hint {text-align:center; font-weight:700; margin-top:.4rem;}
.skill {margin:.8rem 0;}
.skill-top {display:flex; justify-content:space-between; font-weight:600; color:#2E3A3A; margin-bottom:.35rem;}
.lvl {color:#1F7A6F; font-size:.9rem;}
.bar {height:10px; background:#EFE8DE; border-radius:999px; overflow:hidden;}
.bar-fill {height:100%; border-radius:999px; background:linear-gradient(90deg,#2A9D8F,#7CC6B8); animation:grow 1.2s ease-out both;}
.gap {border-inline-start:5px solid #E76F51;}
.gap-title {font-weight:800; font-size:1.1rem; color:#2E3A3A; margin-bottom:.5rem;}
.gap p {margin:.3rem 0; color:#4A5858;}
.proj {display:flex; gap:.9rem; align-items:flex-start;}
.num {min-width:34px; height:34px; line-height:34px; text-align:center; border-radius:50%; color:#fff; font-weight:800; background:linear-gradient(135deg,#2A9D8F,#E76F51);}
.timeline {border-inline-start:3px dashed #CFE5DF; padding-inline-start:1.3rem; margin-inline-start:.6rem;}
.tl {position:relative; margin:0 0 1.1rem;}
.tl::before {content:""; position:absolute; inset-inline-start:-1.78rem; top:.35rem; width:14px; height:14px; border-radius:50%; background:#E76F51; box-shadow:0 0 0 4px #FDEFE3;}
.footer {text-align:center; color:#7A8888; margin:2.5rem 0 1rem; font-size:.95rem;}
.footer a {color:#2A9D8F; font-weight:700; text-decoration:none; margin:0 .3rem;}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)
st.markdown(f"<style>.block-container {{direction:{direction};}}</style>", unsafe_allow_html=True)


# ========== أدوات مساعدة ==========
def esc(x):
    """بتحمي الصفحة من أي رموز غريبة بالنص"""
    return html.escape(str(x))


def level_pct(level):
    l = str(level).lower()
    if "adv" in l or "متقدم" in l:
        return 90
    if "inter" in l or "متوسط" in l:
        return 65
    return 35


def score_ring(score):
    color = "#2A9D8F" if score >= 70 else ("#E9A23B" if score >= 45 else "#E76F51")
    hint = t["hint_high"] if score >= 70 else (t["hint_mid"] if score >= 45 else t["hint_low"])
    r = 70
    c = 2 * 3.1416 * r
    offset = c * (1 - score / 100)
    return (
        f'<div class="card fade ring-wrap">'
        f'<svg width="190" height="190" viewBox="0 0 180 180">'
        f'<circle cx="90" cy="90" r="{r}" stroke="#EFE8DE" stroke-width="14" fill="none"/>'
        f'<circle class="ring" style="--c:{c:.1f}" cx="90" cy="90" r="{r}" stroke="{color}" '
        f'stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="{c:.1f}" '
        f'stroke-dashoffset="{offset:.1f}" transform="rotate(-90 90 90)"/>'
        f'<text x="90" y="102" text-anchor="middle" font-size="38" font-weight="800" fill="{color}">{score}%</text>'
        f'</svg>'
        f'<div class="ring-label">{t["score"]}</div>'
        f'<div class="hint" style="color:{color}">{hint}</div>'
        f'</div>'
    )


def report_text(r, job):
    lines = [f"Masar Report: {job}", f"{t['score']}: {r.match_score}%", "", r.summary, ""]
    lines += [t["tab_strong"]] + [f"- {s.name} ({s.level})" for s in r.strong_skills] + [""]
    lines += [t["tab_gaps"]] + [f"- {m.name}: {m.how_to_learn}" for m in r.missing_skills] + [""]
    lines += [t["tab_projects"]] + [f"- {p}" for p in r.suggested_projects] + [""]
    lines += [t["tab_plan"]] + [f"{i}. {s}" for i, s in enumerate(r.next_steps, 1)]
    return "\n".join(lines)


# ========== زر اللغة ==========
_, col_btn = st.columns([4, 1])
with col_btn:
    if st.button(t["lang_btn"], key="lang_toggle", type="secondary"):
        st.session_state.lang = "ar" if lang == "en" else "en"
        st.rerun()

# ========== العنوان ==========
badges = "".join(f'<span class="badge">{b}</span>' for b in t["badges"])
st.markdown(
    f'<div class="hero fade"><div class="logo">🧭</div>'
    f'<div class="brand">{t["title"]}</div>'
    f'<p class="tag">{t["tagline"]}</p>{badges}</div>',
    unsafe_allow_html=True,
)

# ========== كيف يعمل ==========
if "report" not in st.session_state:
    steps = "".join(
        f'<div class="step"><div class="ic">{ic}</div><b>{title}</b><span>{desc}</span></div>'
        for ic, title, desc in t["how"]
    )
    st.markdown(
        f'<div class="section-title">{t["how_title"]}</div><div class="steps fade">{steps}</div>',
        unsafe_allow_html=True,
    )

# ========== المدخلات ==========
st.markdown(f'<div class="section-title">{t["form_title"]}</div>', unsafe_allow_html=True)
with st.container(key="form"):
    target_job = st.text_input(t["job"], placeholder=t["job_ph"])
    source = st.radio(t["source"], [t["upload"], t["write"]], horizontal=True)
    profile_text = ""
    if source == t["upload"]:
        cv_file = st.file_uploader(t["uploader"], type=["pdf"])
        if cv_file is not None:
            profile_text = read_cv(cv_file)
    else:
        profile_text = st.text_area(t["write"], placeholder=t["profile_ph"], height=150)
    clicked = st.button(t["analyze"], type="primary")

# ========== التحليل ==========
if clicked:
    if not target_job or not profile_text.strip():
        st.warning(t["need_input"])
    else:
        with st.spinner(t["loading"]):
            try:
                language = "Arabic" if lang == "ar" else "English"
                new_report = analyze_skills(profile_text, target_job, language)
                st.session_state.report = new_report
                st.session_state.job = target_job
                save_analysis(target_job, language, new_report)
            except Exception:
                st.error(t["error"])

# ========== النتائج ==========
report = st.session_state.get("report")
if report:
    score = max(0, min(100, int(report.match_score)))
    st.markdown(score_ring(score), unsafe_allow_html=True)
    st.markdown(
        f'<div class="card fade"><div class="gap-title">📝 {t["summary"]}</div>{esc(report.summary)}</div>',
        unsafe_allow_html=True,
    )

    tab1, tab2, tab3, tab4 = st.tabs([t["tab_strong"], t["tab_gaps"], t["tab_projects"], t["tab_plan"]])

    with tab1:
        rows = "".join(
            f'<div class="skill"><div class="skill-top"><span>{esc(s.name)}</span>'
            f'<span class="lvl">{esc(s.level)}</span></div>'
            f'<div class="bar"><div class="bar-fill" style="width:{level_pct(s.level)}%"></div></div></div>'
            for s in report.strong_skills
        )
        st.markdown(f'<div class="card fade">{rows}</div>', unsafe_allow_html=True)

    with tab2:
        for m in report.missing_skills:
            st.markdown(
                f'<div class="card gap fade"><div class="gap-title">🧩 {esc(m.name)}</div>'
                f'<p><b>{t["why"]}:</b> {esc(m.why_it_matters)}</p>'
                f'<p><b>{t["how_learn"]}:</b> {esc(m.how_to_learn)}</p></div>',
                unsafe_allow_html=True,
            )

    with tab3:
        for i, p in enumerate(report.suggested_projects, 1):
            st.markdown(
                f'<div class="card proj fade"><div class="num">{i}</div><div>{esc(p)}</div></div>',
                unsafe_allow_html=True,
            )

    with tab4:
        items = "".join(
            f'<div class="tl"><b>{i}.</b> {esc(s)}</div>' for i, s in enumerate(report.next_steps, 1)
        )
        st.markdown(f'<div class="card fade"><div class="timeline">{items}</div></div>', unsafe_allow_html=True)

    st.download_button(
        t["download"],
        data=report_text(report, st.session_state.get("job", "")),
        file_name="masar_report.txt",
        mime="text/plain",
    )

# ========== سجل التحليلات ==========
with st.sidebar:
    st.markdown(f"### {t['history']}")
    history = get_history()
    if not history:
        st.caption(t["no_history"])
    for created_at, job, s in history:
        st.markdown(f"**{s}%** · {job}")
        st.caption(created_at.replace("T", " ")[:16])

# ========== التوقيع ==========
st.markdown(
    f'<div class="footer">{t["footer"]} <b>{t["name"]}</b><br>'
    f'<a href="{GITHUB_URL}" target="_blank">GitHub</a> · '
    f'<a href="{LINKEDIN_URL}" target="_blank">LinkedIn</a></div>',
    unsafe_allow_html=True,
)