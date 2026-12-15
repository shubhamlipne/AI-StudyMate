import os
import json
import re
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(page_title="AI StudyMate", page_icon="🎓", layout="wide")

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
API_KEY = os.getenv("GEMINI_API_KEY")

st.markdown("""
<style>
.stApp {background: #f5f7fb;}
.block-container {max-width: 1100px; padding-top: 2rem;}
.hero {padding: 28px; border-radius: 18px; color: white;
background: linear-gradient(120deg,#304c9b,#7651b5);}
.hero h1 {color:white; margin:0;}
.small {color:#5b6475;}
div.stButton > button {border-radius:10px; font-weight:600;}
</style>
""", unsafe_allow_html=True)

def ask_ai(prompt):
    if not API_KEY:
        return ("API key is not configured. Add GEMINI_API_KEY to your .env file "
                "and restart the app.")
    try:
        client = genai.Client(api_key=API_KEY)
        response = client.models.generate_content(model=MODEL, contents=prompt)
        return response.text or "The AI returned an empty response. Please try again."
    except Exception as exc:
        return f"AI request failed: {exc}"

st.sidebar.title("🎓 AI StudyMate")
st.sidebar.caption("Personal AI learning assistant")
page = st.sidebar.radio("Choose a tool", ["Home", "AI Tutor", "Notes Summarizer", "Quiz Generator"])
st.sidebar.divider()
st.sidebar.caption("SDG 4 – Quality Education")

if page == "Home":
    st.markdown("""
    <div class="hero">
      <h1>Learn Smarter with AI ✨</h1>
      <p>Your simple learning companion for explanations, revision and practice.</p>
    </div>
    """, unsafe_allow_html=True)
    st.subheader("Learning tools")
    c1, c2, c3 = st.columns(3)
    c1.info("💬 **AI Tutor**\n\nAsk academic questions and receive easy-to-understand explanations.")
    c2.info("📚 **Notes Summarizer**\n\nTurn study material into concise revision notes.")
    c3.info("📝 **Quiz Generator**\n\nCreate multiple-choice questions and check your knowledge.")
    st.success("Select a tool from the sidebar to get started.")
    st.caption("Prototype note: AI responses require a valid Gemini API key and internet access.")

elif page == "AI Tutor":
    st.title("💬 AI Tutor")
    st.write("Ask a question about a subject or academic topic.")
    question = st.text_area("Your question", height=130, placeholder="Example: Explain supervised learning with an example.")
    level = st.selectbox("Explanation level", ["Beginner", "Intermediate", "Exam preparation"])
    if st.button("Get explanation", type="primary"):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            with st.spinner("Preparing your explanation..."):
                answer = ask_ai(
                    f"You are an educational tutor. Explain at {level} level. "
                    "Use simple language, headings and an example. Be accurate and say when unsure.\n\n"
                    f"Student question: {question}"
                )
            st.markdown("### Explanation")
            st.write(answer)

elif page == "Notes Summarizer":
    st.title("📚 Notes Summarizer")
    st.write("Paste your study material and generate revision notes.")
    subject = st.text_input("Subject or topic", placeholder="e.g. Database Management Systems")
    notes = st.text_area("Study material", height=260, placeholder="Paste your notes here...")
    style = st.selectbox("Summary format", ["Short summary", "Detailed notes", "Exam revision points"])
    if st.button("Summarize notes", type="primary"):
        if len(notes.strip()) < 30:
            st.warning("Please paste at least 30 characters of study material.")
        else:
            with st.spinner("Summarizing..."):
                result = ask_ai(
                    f"Create {style} for {subject or 'the given subject'}. "
                    "Use only information supported by the provided text. Use headings and bullets.\n\n"
                    f"STUDY MATERIAL:\n{notes}"
                )
            st.markdown("### Generated notes")
            st.write(result)
            st.download_button("Download summary", result, "studymate_summary.txt", "text/plain")

elif page == "Quiz Generator":
    st.title("📝 Quiz Generator")
    st.write("Generate a multiple-choice quiz on a topic.")
    topic = st.text_input("Quiz topic", placeholder="e.g. Python fundamentals")
    count = st.slider("Number of questions", 3, 8, 5)
    if st.button("Generate quiz", type="primary"):
        if not topic.strip():
            st.warning("Enter a topic first.")
        else:
            prompt = f"""
Create exactly {count} multiple-choice questions on {topic}.
Return ONLY valid JSON, no markdown, in this format:
{{"questions":[{{"question":"...","options":{{"A":"...","B":"...","C":"...","D":"..."}},"answer":"A","explanation":"..."}}]}}
Each answer must be A, B, C or D. Ensure one correct answer per question.
"""
            with st.spinner("Creating quiz..."):
                raw = ask_ai(prompt)
            try:
                cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw.strip(), flags=re.I)
                data = json.loads(cleaned)
                qs = data["questions"]
                if not qs:
                    raise ValueError("No questions returned.")
                st.session_state["quiz_data"] = qs
                st.session_state["quiz_topic"] = topic
                st.session_state["quiz_result"] = None
            except Exception:
                st.error("Could not read the quiz response. Please try generating it again.")
                st.caption(raw[:1500])

    qs = st.session_state.get("quiz_data")
    if qs:
        st.subheader(f"Quiz: {st.session_state.get('quiz_topic', '')}")
        with st.form("quiz_answers"):
            chosen = []
            for i, q in enumerate(qs):
                st.markdown(f"**Q{i+1}. {q['question']}**")
                opts = q["options"]
                val = st.radio(f"Choose an answer for question {i+1}",
                               ["A", "B", "C", "D"],
                               format_func=lambda k, o=opts: f"{k}. {o[k]}",
                               index=None, key=f"q_{i}")
                chosen.append(val)
            submitted = st.form_submit_button("Submit answers")
        if submitted:
            score = sum(1 for i, q in enumerate(qs) if chosen[i] == q["answer"])
            st.session_state["quiz_result"] = (score, len(qs), chosen)
        if st.session_state.get("quiz_result"):
            score, total, answers = st.session_state["quiz_result"]
            st.success(f"Your score: {score} / {total}")
            st.progress(score / total)
            for i, q in enumerate(qs):
                correct = q["answer"]
                st.write(f"**Q{i+1}:** Correct answer: {correct}. {q['options'][correct]}")
                st.caption(q.get("explanation", ""))
                if answers[i] != correct:
                    st.warning(f"Your answer: {answers[i] or 'Not answered'}")
