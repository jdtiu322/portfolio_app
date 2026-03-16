import streamlit as st

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Joaquin David Tiu | Portfolio",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Sora:wght@300;400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Sora', sans-serif;
}

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
    color: #e2e8f0;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1a2e 0%, #0f0f1a 100%);
    border-right: 1px solid #2d3748;
}
section[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

/* Hero name */
.hero-name {
    font-family: 'Space Mono', monospace;
    font-size: 3.2rem;
    font-weight: 700;
    background: linear-gradient(90deg, #63b3ed, #9f7aea, #f687b3);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1.1;
    margin-bottom: 0.2rem;
}

.hero-subtitle {
    font-size: 1.1rem;
    color: #9f7aea;
    font-weight: 600;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-bottom: 1rem;
}

.hero-bio {
    font-size: 1rem;
    color: #a0aec0;
    line-height: 1.8;
    max-width: 600px;
}

/* Cards */
.card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(99,179,237,0.2);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    transition: border-color 0.3s;
}
.card:hover {
    border-color: rgba(99,179,237,0.5);
}

/* Section header */
.section-title {
    font-family: 'Space Mono', monospace;
    font-size: 1.4rem;
    font-weight: 700;
    color: #63b3ed;
    border-left: 4px solid #9f7aea;
    padding-left: 0.75rem;
    margin: 1.5rem 0 1rem 0;
}

/* Tags / badges */
.tag {
    display: inline-block;
    background: rgba(159,122,234,0.15);
    border: 1px solid rgba(159,122,234,0.4);
    color: #d6bcfa;
    border-radius: 20px;
    padding: 3px 12px;
    font-size: 0.78rem;
    margin: 3px;
    font-weight: 600;
}

/* Project card */
.proj-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(99,179,237,0.15);
    border-radius: 12px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 0.8rem;
}
.proj-title {
    font-family: 'Space Mono', monospace;
    font-size: 1rem;
    color: #f6e05e;
    font-weight: 700;
}
.proj-stack {
    font-size: 0.8rem;
    color: #9f7aea;
    margin-bottom: 0.5rem;
}
.proj-desc {
    font-size: 0.88rem;
    color: #a0aec0;
    line-height: 1.7;
}

/* Metric override */
div[data-testid="metric-container"] {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(99,179,237,0.2);
    border-radius: 12px;
    padding: 1rem;
}
div[data-testid="metric-container"] label {
    color: #9f7aea !important;
    font-size: 0.8rem !important;
}
div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
    color: #63b3ed !important;
    font-family: 'Space Mono', monospace !important;
}

/* Timeline dot */
.timeline-item {
    border-left: 2px solid #9f7aea;
    padding-left: 1.2rem;
    margin-bottom: 1.2rem;
    position: relative;
}
.timeline-item::before {
    content: '';
    width: 10px;
    height: 10px;
    background: #9f7aea;
    border-radius: 50%;
    position: absolute;
    left: -6px;
    top: 4px;
}
.timeline-role {
    font-weight: 700;
    color: #e2e8f0;
    font-size: 0.95rem;
}
.timeline-org {
    color: #63b3ed;
    font-size: 0.85rem;
    font-weight: 600;
}
.timeline-date {
    color: #718096;
    font-size: 0.78rem;
}
.timeline-desc {
    color: #a0aec0;
    font-size: 0.85rem;
    line-height: 1.6;
    margin-top: 0.3rem;
}

/* Skill bar label */
.skill-label {
    font-size: 0.85rem;
    color: #cbd5e0;
    margin-bottom: 2px;
    font-weight: 600;
}

/* Contact link */
.contact-link {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(99,179,237,0.2);
    border-radius: 10px;
    padding: 0.8rem 1rem;
    margin-bottom: 0.6rem;
    color: #e2e8f0;
    text-decoration: none;
    font-size: 0.9rem;
}

hr.divider {
    border: none;
    border-top: 1px solid rgba(99,179,237,0.15);
    margin: 1.5rem 0;
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🧭 Navigation")
    page = st.radio("Go to", [
        "🏠 Home",
        "🎓 Education",
        "💼 Experience",
        "🚀 Projects",
        "🛠️ Skills",
        "📬 Contact"
    ])

    st.markdown("---")
    st.markdown("### 📊 Quick Stats")
    st.metric("Projects Built", "6")
    st.metric("Languages Known", "9+")
    st.metric("Years of Study", "4")

    st.markdown("---")
    st.markdown("### 🔗 Links")
    st.markdown("[![GitHub](https://img.shields.io/badge/GitHub-jdtiu322-181717?style=for-the-badge&logo=github)](https://github.com/jdtiu322)")
    st.markdown("📧 jdavid.tiu@gmail.com")
    st.markdown("📱 09615976188")

# ── HOME ─────────────────────────────────────────────────────────────────────
if page == "🏠 Home":
    col1, col2 = st.columns([2, 1], gap="large")

    with col1:
        st.markdown('<div class="hero-name">Joaquin David Tiu</div>', unsafe_allow_html=True)
        st.markdown('<div class="hero-subtitle">🎓 BS Information Technology · CIT-U · 4th Year</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="hero-bio">
        A passionate full-stack developer and tech leader with hands-on experience across mobile, web, and desktop applications.
        From building esports organizations to developing real-world apps during internship, I bring both technical depth
        and leadership skills to every project I take on.
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        tag_list = ["Java", "Flutter", "React", "Python", "Firebase", "MySQL", "Figma", "Git"]
        tags_html = "".join([f'<span class="tag">{t}</span>' for t in tag_list])
        st.markdown(f'<div>{tags_html}</div>', unsafe_allow_html=True)

    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.info("💡 **Open to opportunities!**\n\nCurrently finishing my BS IT degree and looking for roles in mobile/web development.")

    st.markdown('<hr class="divider">', unsafe_allow_html=True)

    # Quick highlights
    st.markdown('<div class="section-title">✨ Highlights</div>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("🏆 Awards", "4", "High School")
    with c2:
        st.metric("💻 Internship", "1", "Vade S-Solutions")
    with c3:
        st.metric("🎮 Esports Roles", "4", "Leadership")
    with c4:
        st.metric("📜 Certifications", "1", "CodeChum Java")

    st.markdown('<hr class="divider">', unsafe_allow_html=True)

    # About me expander
    with st.expander("📖 Read More About Me"):
        st.markdown("""
        I'm **Joaquin David Tiu**, a 4th-year BS Information Technology student at **Cebu Institute of Technology – University**.
        
        My journey in tech started with a deep curiosity for how software works, and over the years I've built projects
        spanning e-commerce platforms, hospital management systems, social media apps, and job-matching platforms.
        
        Beyond code, I've dedicated a significant part of my college life to the **Wildcats Esports League**, rising from
        Assistant Head of Management all the way to Head of League Operations — a role that sharpened my leadership,
        event management, and strategic planning skills.
        
        During my internship at **Vade S-Solutions**, I worked as a Mobile App Developer building a full-stack employee
        tracking app using **Flutter** and **Springboot** — a hands-on experience that solidified my full-stack capabilities.
        """)

# ── EDUCATION ─────────────────────────────────────────────────────────────────
elif page == "🎓 Education":
    st.markdown('<div class="section-title">🎓 Education</div>', unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["🏫 College", "🏫 Senior High School"])

    with tab1:
        st.markdown("""
        <div class="card">
            <div style="font-size:1.15rem; font-weight:700; color:#63b3ed;">Cebu Institute of Technology – University</div>
            <div style="color:#9f7aea; font-size:0.9rem; margin-bottom:0.5rem;">BS Information Technology &nbsp;|&nbsp; 2021 – Present</div>
            <ul style="color:#a0aec0; font-size:0.9rem; line-height:1.9;">
                <li>Successfully passed the <strong style="color:#f6e05e;">CodeChum Java Certification Exams</strong></li>
                <li>Active member of <strong style="color:#f6e05e;">Google Developer Students Club</strong></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with tab2:
        st.markdown("""
        <div class="card">
            <div style="font-size:1.15rem; font-weight:700; color:#63b3ed;">University of San Jose – Recoletos</div>
            <div style="color:#9f7aea; font-size:0.9rem; margin-bottom:0.5rem;">STEM Strand &nbsp;|&nbsp; 2019 – 2021</div>
            <ul style="color:#a0aec0; font-size:0.9rem; line-height:1.9;">
                <li>🎖️ <strong style="color:#f6e05e;">Graduated with Honors</strong></li>
                <li>🏆 <strong style="color:#f6e05e;">Research Excellence Awardee</strong></li>
                <li>🌟 <strong style="color:#f6e05e;">Responsive Young Minds Awardee</strong></li>
                <li>💪 <strong style="color:#f6e05e;">Tough Leaders Awardee</strong></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<hr class="divider">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📜 Certifications</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.success("✅ **CodeChum Java Certification**\n\nIssued by CodeChum · CIT-U")
    with col2:
        st.info("🎓 **Google Developer Students Club**\n\nActive Member · CIT-U Chapter")

# ── EXPERIENCE ───────────────────────────────────────────────────────────────
elif page == "💼 Experience":
    st.markdown('<div class="section-title">🏢 Internship Experience</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <div style="font-size:1.1rem; font-weight:700; color:#f6e05e;">Mobile App Developer Intern</div>
        <div style="color:#63b3ed; font-weight:600;">Vade S-Solutions Company</div>
        <div style="color:#718096; font-size:0.82rem; margin-bottom:0.7rem;">Jul 2024 – Aug 2024</div>
        <ul style="color:#a0aec0; font-size:0.88rem; line-height:1.8;">
            <li>Developed a full-stack <strong style="color:#e2e8f0;">employee tracking mobile application</strong> using Flutter and HTTP requests via Vaadin with Springboot.</li>
            <li>Designed the complete User Interface using <strong style="color:#e2e8f0;">Figma</strong>.</li>
        </ul>
        <div style="margin-top:0.6rem;">
            <span class="tag">Flutter</span><span class="tag">Dart</span><span class="tag">Springboot</span><span class="tag">Vaadin</span><span class="tag">Figma</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">🎮 Leadership Experience</div>', unsafe_allow_html=True)

    leadership = [
        {
            "role": "Head of League Operations",
            "org": "Wildcats Esports League",
            "date": "2025 – Present",
            "desc": "Led strategic planning and coordination of league operations to ensure smooth execution of esports competitions, schedules, and regulations."
        },
        {
            "role": "Vice-President",
            "org": "Wildcats Esports League",
            "date": "2024 – 2025",
            "desc": "Responsible for strategic planning involving different types of events and sponsorships of the organization."
        },
        {
            "role": "Assistant Head of Management",
            "org": "Wildcats Esports League",
            "date": "2021 – 2024",
            "desc": "Supervised multiple esports teams and their respective team managers to increase productivity and development of each player."
        },
        {
            "role": "Team Manager",
            "org": "CIT-U CESAFI E-Sports League",
            "date": "2022 – Present",
            "desc": "Contributed to strategy planning, coordinating media days, managing game day logistics, conducting interviews, and facilitating allowance distribution."
        },
        {
            "role": "Game Coordinator",
            "org": "AcadArena Alliance Games Central Visayas",
            "date": "2023 – 2024",
            "desc": "Served as a statistics analyst, responsible for managing and analyzing game data, identifying patterns, and providing insights into team performance."
        },
    ]

    for item in leadership:
        st.markdown(f"""
        <div class="timeline-item">
            <div class="timeline-role">{item['role']}</div>
            <div class="timeline-org">{item['org']}</div>
            <div class="timeline-date">{item['date']}</div>
            <div class="timeline-desc">{item['desc']}</div>
        </div>
        """, unsafe_allow_html=True)

# ── PROJECTS ─────────────────────────────────────────────────────────────────
elif page == "🚀 Projects":
    st.markdown('<div class="section-title">🚀 Projects</div>', unsafe_allow_html=True)

    projects = [
        {
            "name": "GradSync",
            "stack": "MongoDB · Express · React · Node.js",
            "emoji": "🔗",
            "desc": "A full-stack Job Matching web application using the MERN stack. Features an algorithm that calculates a compatibility percentage between user skills and available job listings.",
            "tags": ["MongoDB", "Express", "React", "Node.js", "MERN"]
        },
        {
            "name": "Suroy",
            "stack": "Dart · Flutter · Firebase",
            "emoji": "🚗",
            "desc": "An Android vehicle rental app where users can rent vehicles from other users. Features real-time location tracking of the renter to ensure vehicle safety of the owner. Led a team of 3.",
            "tags": ["Flutter", "Dart", "Firebase", "Android"]
        },
        {
            "name": "DunganLakaw",
            "stack": "Java · Android Studio · Firebase",
            "emoji": "✈️",
            "desc": "A social media app for travelers to interact with each other. Features schedule handling, forum posting, chat system, and route planning.",
            "tags": ["Java", "Android Studio", "Firebase"]
        },
        {
            "name": "Instahealth System",
            "stack": "PHP · MySQL · HTML · CSS · JavaScript",
            "emoji": "🏥",
            "desc": "A hospital management system with a PHP backend and HTML/CSS/JS frontend. Focused on handling schedules of hospital personnel.",
            "tags": ["PHP", "MySQL", "HTML", "CSS", "JavaScript"]
        },
        {
            "name": "Kitsune",
            "stack": "Java · Apache NetBeans · MySQL",
            "emoji": "🎮",
            "desc": "A video game e-commerce application built with Apache NetBeans and MySQL. Implemented user transaction features including purchasing and refunding products.",
            "tags": ["Java", "NetBeans", "MySQL"]
        },
    ]

    # Filter by tech stack
    all_tags = sorted(set(tag for p in projects for tag in p["tags"]))
    selected_filter = st.selectbox("🔍 Filter by Technology", ["All"] + all_tags)

    filtered = projects if selected_filter == "All" else [p for p in projects if selected_filter in p["tags"]]

    st.markdown(f"**Showing {len(filtered)} project(s)**")
    st.markdown("<br>", unsafe_allow_html=True)

    for proj in filtered:
        with st.expander(f"{proj['emoji']} {proj['name']}  —  {proj['stack']}"):
            st.markdown(f"<div class='proj-desc'>{proj['desc']}</div>", unsafe_allow_html=True)
            tags_html = "".join([f'<span class="tag">{t}</span>' for t in proj["tags"]])
            st.markdown(f"<div style='margin-top:0.6rem;'>{tags_html}</div>", unsafe_allow_html=True)

# ── SKILLS ────────────────────────────────────────────────────────────────────
elif page == "🛠️ Skills":
    st.markdown('<div class="section-title">🛠️ Technical Skills</div>', unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs(["💬 Languages", "📦 Frameworks", "🔧 Dev Tools", "💼 Software"])

    with tab1:
        languages = {
            "Java": 90,
            "Python": 80,
            "Dart / Flutter": 85,
            "JavaScript": 75,
            "PHP": 70,
            "HTML / CSS": 85,
            "C / C++": 65,
        }
        for lang, level in languages.items():
            st.markdown(f'<div class="skill-label">{lang}</div>', unsafe_allow_html=True)
            st.progress(level)
            st.markdown("<br>", unsafe_allow_html=True)

    with tab2:
        frameworks = ["ReactJS", "Node.js", "Django", "Flutter", "Angular"]
        cols = st.columns(3)
        for i, fw in enumerate(frameworks):
            with cols[i % 3]:
                st.markdown(f"""
                <div class="card" style="text-align:center; padding:1rem;">
                    <div style="font-size:1.5rem;">📦</div>
                    <div style="font-weight:700; color:#63b3ed; margin-top:0.3rem;">{fw}</div>
                </div>
                """, unsafe_allow_html=True)

    with tab3:
        tools = ["Git", "GitHub", "VS Code", "PyCharm", "IntelliJ", "Eclipse", "Google Cloud Platform", "Figma", "Android Studio"]
        cols = st.columns(3)
        for i, tool in enumerate(tools):
            with cols[i % 3]:
                st.markdown(f"""
                <div class="card" style="text-align:center; padding:1rem;">
                    <div style="font-size:1.5rem;">🔧</div>
                    <div style="font-weight:700; color:#f6e05e; margin-top:0.3rem;">{tool}</div>
                </div>
                """, unsafe_allow_html=True)

    with tab4:
        software = ["Microsoft Office Suite", "AnyDesk", "ClickUp", "Jira"]
        for sw in software:
            st.markdown(f"""
            <div class="card" style="display:flex; align-items:center; gap:0.8rem; padding:0.8rem 1.2rem;">
                <span style="font-size:1.3rem;">💼</span>
                <span style="font-weight:600; color:#e2e8f0;">{sw}</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<hr class="divider">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">🧠 Soft Skills</div>', unsafe_allow_html=True)

    soft_skills = {
        "Leadership & Team Management": 95,
        "Strategic Planning": 90,
        "Communication": 88,
        "Problem Solving": 85,
        "Event Coordination": 92,
    }
    col1, col2 = st.columns(2)
    items = list(soft_skills.items())
    for i, (skill, val) in enumerate(items):
        with (col1 if i % 2 == 0 else col2):
            st.markdown(f'<div class="skill-label">{skill}</div>', unsafe_allow_html=True)
            st.progress(val)
            st.markdown("<br>", unsafe_allow_html=True)

# ── CONTACT ───────────────────────────────────────────────────────────────────
elif page == "📬 Contact":
    st.markdown('<div class="section-title">📬 Get In Touch</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.markdown("""
        <div class="card">
            <div style="font-size:1rem; color:#a0aec0; line-height:1.8;">
            I'm currently open to internship continuations, full-time roles, freelance projects, 
            or any interesting collaboration. Feel free to reach out!
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <a class="contact-link" href="mailto:jdavid.tiu@gmail.com">
            📧 &nbsp; jdavid.tiu@gmail.com
        </a>
        <a class="contact-link" href="https://github.com/jdtiu322" target="_blank">
            🐙 &nbsp; github.com/jdtiu322
        </a>
        <div class="contact-link">
            📱 &nbsp; 09615976188
        </div>
        <div class="contact-link">
            📍 &nbsp; Cebu, Philippines
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("### ✉️ Send a Message")
        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        subject = st.selectbox("Subject", [
            "Job Opportunity",
            "Freelance Project",
            "Collaboration",
            "Just Saying Hi!",
            "Other"
        ])
        message = st.text_area("Message", height=130)

        if st.button("🚀 Send Message", use_container_width=True):
            if name and email and message:
                st.success(f"✅ Thanks **{name}**! Your message has been received. I'll get back to you soon at **{email}**.")
                st.balloons()
            else:
                st.warning("⚠️ Please fill in all fields before sending.")

    st.markdown('<hr class="divider">', unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center; color:#4a5568; font-size:0.8rem; padding:1rem 0;">
        Built with ❤️ using <strong style="color:#9f7aea;">Streamlit</strong> · Joaquin David Tiu © 2025
    </div>
    """, unsafe_allow_html=True)
