# RAG-Based College FAQ Chatbot

A Retrieval-Augmented Generation chatbot that answers **only** from a supplied FAQ dataset.
If the answer is not in the dataset it replies:
`I could not find this information in the provided dataset.`

## Architecture
User question → Sentence-Transformers embedding → FAISS top-k search → similarity threshold →
Groq LLM (context-only prompt) → grounded answer → Streamlit UI

If no retrieved record passes the similarity threshold, the fallback is returned **without calling the LLM**.

## Tech stack
Python, Pandas, Sentence Transformers (`all-MiniLM-L6-v2`), FAISS, Groq API, Streamlit.

## Dataset
`data/college_faq.csv` — 25 FAQ rows about a **fictional** "Sample College" (fees, dates and
contacts are made up for this assignment). Columns: `question`, `answer`.
To use your own data, provide a CSV/JSON with those two columns and set `DATASET_PATH`.

## Setup
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then put your GROQ_API_KEY in .env
```
Get a key at https://console.groq.com. Check the Groq model catalog and set `GROQ_MODEL` if the default is unavailable.

## Run
```bash
streamlit run app.py
```
The first run downloads the embedding model and builds the FAISS index (cached in `index_store/`).

## Test
```bash
python tests/run_tests.py
```
Runs 12 factual / paraphrased / out-of-dataset questions and writes `test_report.md`.
Review the "Grounded?" column manually and commit the real report.

## Sample questions
- Supported: "What is the admission eligibility for Computer Science?"
- Paraphrased: "Does the institution help students find jobs?"
- Unsupported: "What is the hostel fee for international students?" → fallback

## Tuning
`SIM_THRESHOLD` (default 0.35) controls how strict retrieval is. Too low lets unrelated rows
through; too high rejects valid paraphrases. Tune it with the test script.

## Security
API keys live only in `.env` (git-ignored). Never commit it.
