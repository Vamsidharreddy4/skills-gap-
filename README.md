# 🤖 AI Skill Gap Analysis Agent

An intelligent career assistant that analyzes the gap between a user's current skills and their target tech role, generating a customized 4-week learning roadmap.

## 🚀 The Problem & Solution
As a fresher, it's hard to know exactly what industry standards are for roles like "Backend Developer." This agent uses **Google Gemini 2.0/2.5** to bridge that gap by providing market-aligned skill assessments and actionable projects.

## 🛠️ Tech Stack
- **Language:** Python 3.13
- **AI Engine:** Google Gemini API (1.5-Flash / 2.0-Flash)
- **Frontend:** Streamlit (Web UI)
- **Database:** SQLite (Persistence for search history)
- **Environment:** Dotenv (Security)

## ✨ Key Features
- **Instant Gap Analysis:** Compares your current stack against professional requirements.
- **Custom Learning Roadmap:** Generates a week-by-week study plan.
- **Project Recommendations:** Suggests 3 specific portfolio projects to build.
- **History Tracking:** Automatically saves your past analyses to a local database.
- **Robust Error Handling:** Specifically handles API Rate Limits (429 errors) to ensure a smooth user experience.

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Rids09/AI-Skill-Gap-Analysis-Agent.git]
   cd ai-skill-gap-agent
