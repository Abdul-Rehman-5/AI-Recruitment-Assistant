<div align="center">

# ⚡ RecruitIQ
### AI-Powered Candidate Screening Platform

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.138-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.58-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)
[![Gemini](https://img.shields.io/badge/Gemini-2.5%20Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://aistudio.google.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

**RecruitIQ is an enterprise-grade AI recruitment platform that automates candidate screening, resume ranking, skill gap analysis, and interview question generation — powered by Google Gemini AI and Sentence Transformers.**

[Features](#-features) • [Tech Stack](#-tech-stack) • [Getting Started](#-getting-started) • [Docker](#-docker-setup) • [Project Structure](#-project-structure) • [API Reference](#-api-reference)

---

</div>

## 🎯 What is RecruitIQ?

RecruitIQ eliminates the manual effort of resume screening by combining **semantic similarity matching**, **skill gap analysis**, and **Google Gemini AI** to automatically rank candidates, identify strengths and weaknesses, and generate tailored interview questions — all in one beautiful dashboard.

> Upload resumes → Get AI-ranked candidates → Export PDF reports → Ready to interview.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📄 **Resume Parsing** | Extracts text, name, email, and phone from PDF resumes automatically |
| 🧠 **Semantic Matching** | Uses MiniLM sentence transformers to compare resume content with job description |
| 🎯 **Skill Gap Analysis** | Identifies matched and missing skills between candidate and job requirements |
| 📊 **ATS Scoring** | Calculates a weighted final score (60% skill match + 40% semantic similarity) |
| 🏆 **Candidate Ranking** | Ranks all candidates by ATS score with visual comparison charts |
| 🤖 **Gemini AI Analysis** | Generates strengths, weaknesses, recommendations, and hiring assessment |a 
| 🎤 **Interview Questions** | Auto-generates tailored technical, project, and behavioral questions per candidate |
| 📄 **PDF Report Export** | One-click professional PDF report export for each candidate |
| 📈 **Visual Analytics** | Interactive Plotly charts for ATS comparison and skill vs semantic scores |
| 🐳 **Docker Ready** | Full containerization with Docker Compose for one-command deployment |

---

## 🛠 Tech Stack

### Backend
| Technology | Purpose | Version |
|---|---|---|
| **FastAPI** | REST API framework | 0.138 |
| **Uvicorn** | ASGI server | 0.49 |
| **Sentence Transformers** | Semantic embedding (MiniLM) | 5.6 |
| **PyTorch (CPU)** | ML inference engine | 2.4.1 |
| **pdfplumber** | PDF text extraction | 0.11 |
| **scikit-learn** | Cosine similarity calculation | 1.9 |
| **Google Generative AI** | Gemini 2.5 Flash API | 0.8.6 |
| **ReportLab** | PDF report generation | 5.0 |
| **python-dotenv** | Environment variable management | 1.2 |

### Frontend
| Technology | Purpose | Version |
|---|---|---|
| **Streamlit** | Web UI framework | 1.58 |
| **Plotly** | Interactive charts | 6.8 |
| **Pandas** | Data manipulation | 3.0 |

### DevOps
| Technology | Purpose |
|---|---|
| **Docker** | Containerization |
| **Docker Compose** | Multi-container orchestration |

---

## 🏗 Project Structure

```
AI-Recruitment-Assistant/
│
├── 🐳 Dockerfile.backend          # Backend container recipe
├── 🐳 Dockerfile.frontend         # Frontend container recipe
├── 🐳 docker-compose.yml          # Multi-container orchestration
├── 📋 requirements.txt            # Python dependencies
├── 🔒 .gitignore                  # Git ignored files
├── 🔒 .dockerignore               # Docker ignored files
├── 🔑 .env                        # Environment variables (not in repo)
│
├── 📁 backend/
│   ├── main.py                    # FastAPI app entry point
│   ├── __init__.py
│   │
│   ├── 📁 routes/
│   │   └── analyze.py             # /analyze POST endpoint
│   │
│   └── 📁 services/
│       ├── candidate_parser.py    # Extract name, email, phone
│       ├── embedding.py           # MiniLM sentence embeddings
│       ├── feedback.py            # Recruiter feedback generation
│       ├── gemini_service.py      # Gemini AI integration
│       ├── parser.py              # PDF text extraction
│       ├── pdf_report.py          # PDF report generation
│       ├── ranking.py             # Candidate ranking logic
│       ├── similarity.py          # Cosine similarity calculation
│       └── skill_matcher.py       # Skill extraction & matching
│
├── 📁 frontend/
│   └── app.py                     # Streamlit UI
│
├── 📁 uploads/                    # Uploaded resumes (not in repo)
│
└── 📁 tests/
    ├── test_candidate.py
    ├── test_env.py
    ├── test_gemini.py
    ├── test_ranking.py
    ├── test_similarity.py
    └── test_skills.py
```

---

## 🚀 Getting Started

### Prerequisites

| Requirement | Version | Download |
|---|---|---|
| Python | 3.11+ | [python.org](https://python.org) |
| Docker Desktop | Latest | [docker.com](https://docker.com) |
| Git | Latest | [git-scm.com](https://git-scm.com) |
| Gemini API Key | — | [aistudio.google.com](https://aistudio.google.com) |

---

### Option 1 — 🐳 Docker (Recommended)

The easiest way. No Python setup needed.

**Step 1 — Clone the repository:**
```bash
git clone https://github.com/Abdul-Rehman-5/AI-Recruitment-Assistant.git
cd AI-Recruitment-Assistant
```

**Step 2 — Create your `.env` file:**
```bash
# Create a file named .env in the root folder
GEMINI_API_KEY=your_gemini_api_key_here
```

**Step 3 — Run with Docker:**
```bash
docker compose up
```

**Step 4 — Open in browser:**
```
http://localhost:8501
```

> ⚠️ First run takes 10-15 minutes to download dependencies. Subsequent runs start in seconds.

---

### Option 2 — 🐍 Manual Setup

**Step 1 — Clone and enter folder:**
```bash
git clone https://github.com/Abdul-Rehman-5/AI-Recruitment-Assistant.git
cd AI-Recruitment-Assistant
```

**Step 2 — Create virtual environment:**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

**Step 3 — Install dependencies:**
```bash
pip install -r requirements.txt
```

**Step 4 — Create `.env` file:**
```
GEMINI_API_KEY=your_gemini_api_key_here
```

**Step 5 — Run backend** (Terminal 1):
```bash
uvicorn backend.main:app --reload
```

**Step 6 — Run frontend** (Terminal 2):
```bash
streamlit run frontend/app.py
```

**Step 7 — Open browser:**
```
http://localhost:8501
```

---

## 🔑 Getting a Gemini API Key

1. Go to **https://aistudio.google.com**
2. Sign in with your Google account
3. Click **"Get API Key"**
4. Click **"Create API Key"**
5. Copy the key and paste it in your `.env` file

> The free tier allows **1,500 requests/day** and **15 requests/minute** — sufficient for personal and portfolio use.

---

## 🐳 Docker Setup

### Start the app:
```bash
docker compose up
```

### Start in background:
```bash
docker compose up -d
```

### Stop the app:
```bash
docker compose down
```

### Rebuild after code changes:
```bash
docker compose up --build
```

### View logs:
```bash
docker compose logs -f
```

---

## 📡 API Reference

### `POST /analyze`

Analyzes a resume against a job description.

**Request:**
| Field | Type | Description |
|---|---|---|
| `resume` | File (PDF) | Candidate's resume |
| `job_description` | String | Full job description text |

**Response:**
```json
{
  "candidate_name": "John Doe",
  "email": "john@example.com",
  "phone": "+1234567890",
  "semantic_score": 78.5,
  "skill_score": 82.3,
  "final_score": 80.9,
  "matched_skills": ["Python", "FastAPI", "Docker"],
  "missing_skills": ["Kubernetes", "AWS"],
  "feedback": ["Strong backend experience", "Missing cloud skills"],
  "ai_analysis": {
    "strengths": ["..."],
    "weaknesses": ["..."],
    "recommendations": ["..."],
    "hiring_assessment": "..."
  },
  "interview_questions": {
    "technical": ["...", "..."],
    "project": ["...", "..."],
    "behavioral": ["...", "..."]
  }
}
```

---

## 🧠 How It Works

```
┌─────────────────────────────────────────────────────────┐
│                    USER UPLOADS RESUME                   │
└────────────────────────┬────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│                  PDF TEXT EXTRACTION                     │
│              pdfplumber → raw resume text                │
└────────────────────────┬────────────────────────────────┘
                         │
           ┌─────────────┴─────────────┐
           ▼                           ▼
┌──────────────────┐         ┌──────────────────────┐
│ SEMANTIC SCORING │         │   SKILL MATCHING     │
│                  │         │                      │
│ MiniLM encodes   │         │ Extract skills from  │
│ resume + JD into │         │ resume and JD        │
│ vectors          │         │ Compare overlap      │
│                  │         │                      │
│ Cosine similarity│         │ Matched / Missing    │
│ = semantic score │         │ = skill score        │
└────────┬─────────┘         └──────────┬───────────┘
         │                              │
         └──────────────┬───────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────┐
│                   FINAL ATS SCORE                        │
│         (Skill Score × 0.6) + (Semantic × 0.4)          │
└────────────────────────┬────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│                  GEMINI AI ANALYSIS                      │
│     Strengths · Weaknesses · Recommendations            │
│     Hiring Assessment · Interview Questions              │
└────────────────────────┬────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│              STREAMLIT DASHBOARD + PDF EXPORT            │
└─────────────────────────────────────────────────────────┘
```

---

## 📊 Scoring Formula

| Component | Weight | Method |
|---|---|---|
| **Skill Match Score** | 60% | Keyword extraction + overlap comparison |
| **Semantic Score** | 40% | MiniLM embeddings + cosine similarity |
| **Final ATS Score** | 100% | Weighted combination of both |

---

## 🔒 Environment Variables

| Variable | Required | Description |
|---|---|---|
| `GEMINI_API_KEY` | ✅ Yes | Google Gemini API key |
| `BACKEND_URL` | 🐳 Docker only | Backend service URL (auto-set in Docker) |

> ⚠️ Never commit your `.env` file to GitHub. It is already in `.gitignore`.

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m "Add amazing feature"`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

Built with ❤️ using FastAPI, Streamlit, and Google Gemini AI.

---

<div align="center">

⭐ **If you found this useful, please star the repository!** ⭐

</div>
