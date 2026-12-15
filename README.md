# 🎓 AI StudyMate – AI-Powered Personalized Learning Assistant

<p align="center">
  <b>Making Learning Smarter, Easier and More Accessible with Artificial Intelligence</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit" />
  <img src="https://img.shields.io/badge/AI-Google%20Gemini-4285F4?logo=google" />
  <img src="https://img.shields.io/badge/SDG-4%20Quality%20Education-green" />
  <img src="https://img.shields.io/badge/Project-Completed-success" />
</p>

---

## 📌 Project Overview

**AI StudyMate** is an AI-powered personalized learning assistant developed to make education more accessible, interactive, and effective.

The application uses Generative Artificial Intelligence to help students understand academic concepts, summarize lengthy study materials, and practice their knowledge through automatically generated quizzes.

Built using Python, Streamlit, and Google Gemini API, AI StudyMate provides three essential learning tools through a simple and user-friendly web interface.

This project is developed in alignment with **United Nations Sustainable Development Goal 4 (SDG 4): Quality Education**.

## 🎯 Sustainable Development Goal

### SDG 4 – Quality Education

SDG 4 aims to ensure inclusive and equitable quality education and promote lifelong learning opportunities for everyone.

AI StudyMate contributes to this goal by:

- Providing accessible AI-powered learning assistance.
- Helping students understand difficult academic concepts.
- Supporting effective study and revision.
- Encouraging independent and personalized learning.
- Providing opportunities for self-assessment through quizzes.

## ✨ Key Features

### 🤖 1. AI Tutor

An intelligent educational assistant that helps students understand different academic topics.

- Answers academic questions using Google Gemini.
- Explains complex concepts in simple language.
- Provides structured explanations and real-life examples.
- Supports different learning levels.

### 📝 2. Notes Summarizer

An AI-powered tool that converts lengthy study material into concise and organized notes.

- Summarizes user-provided study material.
- Extracts important concepts and key points.
- Organizes information using headings and bullet points.
- Supports easier revision and understanding.
- Allows generated notes to be downloaded.

### 🧠 3. Quiz Generator

An interactive quiz tool that helps students evaluate their knowledge.

- Automatically generates multiple-choice questions.
- Creates quizzes from a given topic.
- Allows students to select answers interactively.
- Calculates quiz scores.
- Displays correct answers and explanations.

## 🖥️ Application Screenshots

Screenshots of the running application will be added here.

### Home Page
![AI StudyMate Home](screenshots/home.png)

### AI Tutor
![AI Tutor](screenshots/ai-tutor.png)

### Notes Summarizer
![Notes Summarizer](screenshots/notes-summarizer.png)

### Quiz Generator
![Quiz Generator](screenshots/quiz-generator.png)

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application framework |
| Google Gemini API | AI-generated responses and content |
| Google Gen AI SDK | Integration with Gemini |
| python-dotenv | Secure environment variable management |
| VS Code | Development environment |

## ⚙️ Installation and Setup

Follow these instructions to run AI StudyMate on your local machine.

### Prerequisites

- Python 3.10 or later
- Visual Studio Code or another Python IDE
- Internet connection
- Google Gemini API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/shubhamlipne/AI-StudyMate.git
cd AI-StudyMate
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Gemini API

1. Visit https://aistudio.google.com/apikey
2. Generate your Google Gemini API key.
3. Create a copy of `.env.example` and rename it to `.env`.
4. Add your API key:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

**Important:** Never share or upload your actual API key to GitHub.

### Step 5: Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

http://localhost:8501

## 📂 Project Structure

```text
AI-StudyMate/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
└── screenshots/
    ├── home.png
    ├── ai-tutor.png
    ├── notes-summarizer.png
    └── quiz-generator.png
```

## 🔄 Application Workflow

1. The student opens the AI StudyMate web application.
2. The student selects a learning tool from the sidebar.
3. The student enters a question, study notes, or quiz topic.
4. The application sends the relevant prompt to Google Gemini API.
5. Gemini processes the request and generates educational content.
6. The application displays the generated response to the student.

## 🌍 Expected Impact

AI StudyMate aims to:

- Improve access to AI-assisted educational resources.
- Reduce the time required for study material revision.
- Support students in understanding difficult subjects.
- Encourage active learning and knowledge assessment.
- Promote the use of Artificial Intelligence in education.

## 🔮 Future Scope

The project can be enhanced with the following features:

- PDF and document upload for automatic summarization.
- Student registration and login.
- Personalized study plans.
- Multilingual learning support.
- Learning progress tracking and analytics.
- Voice-based AI tutoring.
- Database integration for storing student learning history.

## ⚠️ Current Limitations

- Requires an active internet connection.
- Requires a valid Google Gemini API key.
- AI-generated responses may occasionally contain inaccuracies and should be verified.
- Student accounts and persistent learning history are not currently implemented.

## 👨‍💻 Project Information

| Detail | Information |
|---|---|
| Project Name | AI StudyMate |
| Project Domain | Artificial Intelligence / EdTech |
| SDG Alignment | SDG 4 – Quality Education |
| Programming Language | Python |
| Framework | Streamlit |
| AI Integration | Google Gemini API |
| Project Type | AI-Powered Web Application |

## 👨‍🎓 Developed By

**Shubham Lipne**

Final-Year B.E. Computer Engineering Student

## 🙏 Acknowledgement

This project demonstrates the practical application of Generative Artificial Intelligence in education. Special acknowledgement to Google Gemini, Streamlit, Python, and the open-source developer community for providing the technologies used in this project.

---

<p align="center">
  <b>AI StudyMate – Learn Smarter. Learn Better. Learn with AI. 🚀</b>
</p>

<p align="center">
  Supporting UN Sustainable Development Goal 4: Quality Education.
</p>
