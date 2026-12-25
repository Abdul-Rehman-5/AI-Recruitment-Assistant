# RecruitIQ

An AI recruitment assistant. Upload resumes and a job description, and get back a ranked shortlist with the reasons behind it.

## What it does

- **Reads PDF resumes** and extracts the name, email, phone number and skills.
- **Ranks candidates** by how well they match the job description.
- **Explains each candidate** with strengths, gaps and a short assessment, written by Google Gemini.
- **Prepares the interview** with technical, project and behavioral questions for each candidate.
- **Exports a PDF report** for each candidate.

## How the score works

| Part | Weight | How it is measured |
|---|---|---|
| Skill match | 60% | Skills in the job description that also appear in the resume |
| Semantic similarity | 40% | Cosine similarity of MiniLM sentence embeddings |

Gemini writes the explanations only. It never changes the score, so the ranking still works when Gemini is unavailable.

## Built with

FastAPI, Streamlit, Sentence Transformers, scikit-learn, Google Gemini, pdfplumber, ReportLab, Plotly and Docker.

## Run it

You need a [Gemini API key](https://aistudio.google.com). Clone the repository and create a file named `.env` in its main folder:

```
GEMINI_API_KEY=your_key_here
```

### With Docker

```bash
docker compose up --build
```

Open http://localhost:8501. The first build takes a while, because it downloads PyTorch.

### Without Docker

You need Python 3.11.

```bash
python -m venv venv
venv\Scripts\activate        # Mac or Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

Then, in a second terminal with the same environment:

```bash
streamlit run frontend/app.py
```

## API

`POST /analyze` takes a form with two fields, `resume` (a PDF file) and `job_description` (text). It returns the scores, matched and missing skills, the AI analysis and the interview questions as JSON. With the backend running, the full reference is at http://localhost:8000/docs.

## Project structure

```
backend/
  main.py             FastAPI app
  routes/analyze.py   The /analyze endpoint
  services/           Parsing, embeddings, skills, scoring, Gemini, PDF report
frontend/app.py       Streamlit dashboard
data/skills.json      The skills it can recognise
tests/                Automated tests
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

The tests use stand-ins for Gemini and the embedding model, so they need no API key.

## Privacy and security

- The app does not save resumes to disk.
- The resume text is sent to Google Gemini for the written analysis. Get the candidates' consent before using real resumes.
- The app has no login. Docker Compose makes it available on your own computer only, so add authentication before you put it on a network.

## Limitations

- It recognises only the skills listed in `data/skills.json`, and only by that exact name. The exceptions: when a job asks for SQL, MySQL or PostgreSQL on the resume also counts, and when it asks for Git, GitHub also counts. It does not work the other way round.
- It reads text PDFs, not scanned images.
- The ranking has not been tested against human recruiters. Use it to support a decision, not to make one.

## License

[MIT](LICENSE)
