
# 🎓 AI StudyMate – AI-Powered Personalized Learning Assistant

An AI-powered educational assistant designed to make learning easier, smarter, and more accessible using Artificial Intelligence.

**Developed in alignment with UN Sustainable Development Goal 4 (SDG 4): Quality Education.**

---

## 📌 Project Overview

AI StudyMate is a web-based learning assistant developed using Python, Streamlit, and Google Gemini API. It helps students understand academic concepts, convert lengthy study material into concise notes, and practice through automatically generated quizzes.

The project demonstrates how Generative AI can support personalized learning and improve access to educational resources.

## 🎯 Sustainable Development Goal

**SDG 4 – Quality Education**

This project supports SDG 4 by providing accessible AI-powered learning assistance that helps students understand concepts, revise academic material, and evaluate their knowledge.

## ✨ Key Features

### 1. 🤖 AI Tutor
- Provides AI-generated explanations for academic questions.
- Helps students understand difficult topics in simple language.
- Supports personalized learning based on the selected learning level.

### 2. 📝 Notes Summarizer
- Converts lengthy study material into concise notes.
- Organizes information into headings and bullet points.
- Supports easier revision and understanding.

### 3. 🧠 Quiz Generator
- Automatically generates multiple-choice questions.
- Allows students to attempt interactive quizzes.
- Displays scores and correct answers to support self-assessment.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Google Gemini API | Generative AI capabilities |
| Google Gen AI SDK | Gemini API integration |
| python-dotenv | Environment variable management |

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.10 or later
- Visual Studio Code or another Python editor
- Google Gemini API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/AI-StudyMate-SDG4.git
cd AI-StudyMate-SDG4
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure the API Key

1. Obtain an API key from https://aistudio.google.com/apikey
2. Copy `.env.example` and rename the copy to `.env`.
3. Add your API key:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Keep your API key private. Never commit the `.env` file to GitHub.

### Step 5: Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

`http://localhost:8501`

## 📁 Project Structure

```text
AI-StudyMate-SDG4/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 🌍 Impact and Benefits

- Makes AI-assisted learning more accessible.
- Helps students save time during revision.
- Encourages self-learning and independent practice.
- Supports personalized educational experiences.
- Demonstrates practical use of Generative AI in education.

## 🔮 Future Scope

- Support for PDF and document uploads.
- Student login and learning history.
- Personalized study plans.
- Multilingual learning support.
- Performance tracking and progress analytics.
- Voice-based AI tutoring.

## ⚠️ Current Limitations

- Requires an internet connection and a valid Gemini API key.
- AI-generated content may occasionally contain inaccuracies and should be verified.
- This prototype does not currently provide persistent student accounts or database-based learning history.

## 🎓 Project Information

**Project Name:** AI StudyMate  
**Domain:** Artificial Intelligence / Generative AI / EdTech  
**SDG:** United Nations SDG 4 – Quality Education  
**Framework:** Streamlit  
**Language:** Python

---

⭐ If you find this project useful, consider starring the repository.

**Note:** This project is an educational prototype developed to demonstrate the application of Generative AI in supporting quality education.