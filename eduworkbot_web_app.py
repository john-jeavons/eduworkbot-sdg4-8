# =============================================
# EduWorkBot — Enhanced Web App (Streamlit)
# Final Project — PowerLearn Project Africa
# Supports UN SDG 4 & SDG 8
# =============================================

import streamlit as st

# Learning paths
LEARNING_PATHS = {
    "Python": [
        "Week 1: PowerLearn Project Africa — Python Basics",
        "Week 2: freeCodeCamp — Python for Beginners (4 hrs)",
        "Week 3: Build a simple project (e.g., calculator, quiz)",
        "Week 4: Join PowerLearn community & share your code!"
    ],
    "Web Development": [
        "Week 1: HTML & CSS (freeCodeCamp)",
        "Week 2: JavaScript basics (Scrimba or YouTube)",
        "Week 3: Build a portfolio page",
        "Week 4: Deploy on GitHub Pages (free!)"
    ],
    "Data Analysis": [
        "Week 1: Excel & Google Sheets (Zebra BI tutorials)",
        "Week 2: Python Pandas (Kaggle Learn)",
        "Week 3: Analyze a dataset (e.g., African startup funding)",
        "Week 4: Visualize with Matplotlib/Seaborn"
    ]
}

# Main responses (unchanged)
RESPONSES = {
    "learn_skill": (
        "🌟 Great choice! I recommend starting with **PowerLearn Project Africa's free courses**:\n"
        "→ Python & AI: https://powerlearnproject.org/courses\n"
        "→ Web Development: Try freeCodeCamp or ALX Africa\n"
        "→ Data Skills: Kaggle Learn (free & beginner-friendly)"
    ),
    "find_jobs": (
        "💼 Here are trusted platforms for African youth:\n"
        "→ Kenya/Nigeria: BrighterMonday (www.brightermonday.com)\n"
        "→ East Africa: Fuzu (www.fuzu.com)\n"
        "→ Tech Internships: Andela, ALX Talent, PowerLearn Job Board\n"
        "→ Freelancing: Upwork, Fiverr (start small!)"
    ),
    "build_cv": (
        "📄 Use the **CV Builder** below to generate your summary!"
    ),
    "mock_interview": (
        "🎤 Let’s practice! Here’s a common question:\n"
        "**Q: Tell me about yourself.**\n"
        "**A:** 'I’m a passionate learner from [your country], currently building skills in [e.g., Python/data analysis] through PowerLearn Project Africa. I’m eager to contribute to innovative teams solving real problems.'\n\n"
        "Want another question? Just ask 'Next interview question'!"
    ),
    "sdg_info": (
        "🌱 **SDG 4**: Ensure inclusive and equitable quality education for all.\n"
        "🌱 **SDG 8**: Promote sustained, inclusive economic growth, full employment, and decent work.\n\n"
        "By learning digital skills and entering the workforce, YOU are advancing both — especially in Africa!"
    ),
    "fallback": (
        "🤖 Hmm, I didn’t quite get that. But I can help with:\n"
        "• Learning new skills\n"
        "• Finding jobs\n"
        "• Building your CV\n"
        "• Practicing interviews\n"
        "• Understanding SDG 4 & 8\n\n"
        "Try the tools below!"
    )
}

def detect_intent(user_input):
    user_input = user_input.lower()
    if any(word in user_input for word in ["learn", "course", "study", "skill", "python", "coding", "tutorial"]):
        return "learn_skill"
    elif any(word in user_input for word in ["job", "work", "hiring", "intern", "career", "opportunity", "employment"]):
        return "find_jobs"
    elif any(word in user_input for word in ["cv", "resume", "portfolio", "cover letter"]):
        return "build_cv"
    elif any(word in user_input for word in ["interview", "mock", "question", "practice"]):
        return "mock_interview"
    elif any(word in user_input for word in ["sdg", "goal 4", "goal 8", "sustainable development", "un goals"]):
        return "sdg_info"
    else:
        return "fallback"

# ============= STREAMLIT APP =============
st.set_page_config(page_title="EduWorkBot", page_icon="🎓", layout="centered")
st.title("🎓 EduWorkBot")
st.markdown("Your AI guide to **SDG 4 (Quality Education)** & **SDG 8 (Decent Work)** in Africa! 🌍")

# --- Main Chat ---
st.subheader("💬 Quick Help")
user_input = st.text_input("Ask anything:", placeholder="e.g., How do I find internships?")
if user_input:
    intent = detect_intent(user_input)
    st.markdown(f"**🤖:**\n\n{RESPONSES[intent]}")

st.markdown("---")

# --- NEW FEATURE 1: Learning Path ---
st.subheader("🚀 Get Your Personal Learning Plan")
skill = st.selectbox("Choose a skill to learn:", ["Python", "Web Development", "Data Analysis"])
if st.button("Generate My 4-Week Plan"):
    st.success("Your learning journey starts now! 🌱")
    for i, step in enumerate(LEARNING_PATHS[skill], 1):
        st.write(f"**Week {i}:** {step}")
    st.info("💡 All resources are FREE and beginner-friendly!")

st.markdown("---")

# --- NEW FEATURE 2: CV Builder ---
st.subheader("📄 Build Your CV Summary")
name = st.text_input("Your name")
country = st.text_input("Country (e.g., Kenya, Nigeria)")
skill_focus = st.selectbox("Your main skill", ["Python Programming", "Web Development", "Data Analysis", "Digital Marketing"])
experience = st.text_area("Brief experience or projects (1–2 lines)", 
                         placeholder="e.g., Built a weather app using Python | Volunteered as digital literacy tutor")

if st.button("Generate CV Summary"):
    if name and country and experience:
        cv_text = f"""**{name}**  
{country} | Aspiring {skill_focus} Professional  

{experience}  

- Currently upskilling via PowerLearn Project Africa to advance SDG 4 & 8  
- Passionate about using tech to solve African challenges  
- Fast learner, team player, and problem-solver  
"""
        st.text_area("Your CV Summary", cv_text, height=200)
        st.download_button("📥 Download as .txt", cv_text, file_name="my_cv_summary.txt")
    else:
        st.warning("⚠️ Please fill in all fields.")

# --- Footer ---
st.markdown("---")
st.caption("Built by a PowerLearn Project Africa student • Supports UN SDG 4 & 8")
