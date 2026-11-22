# AI Labor Market Data Pipeline

An Extract → Load → Transform → Analyze (ELTA) pipeline that combines three very different data sources to study the AI job market: which skills are in demand, how salaries are distributed, and how public interest in AI roles is changing.

![Pipeline diagram](diagrams/PipeLine_Diagram.png)

## Data sources

| Source | Type | What it provides |
|---|---|---|
| Kaggle AI jobs dataset | Structured (CSV) | Job titles, salaries (USD), required AI skills |
| Google Trends (`pytrends`) | Time series | Normalised search interest (0–100) for AI-job keywords |
| NewsAPI | Semi-structured / text | AI-related news articles with title, description, content and metadata |

## Pipeline

```
extract/                       run_pipeline.py                    transform/clean_transform.py      notebooks/analysis.ipynb
  load_kaggle.py      ─┐
  extract_trends.py    ├──► raw data ──► data/processed/ (CSV + JSON) ──► data/cleaned/ ──► visual analysis
  extract_newsapi.py  ─┘
```

1. **Extract & load** (`run_pipeline.py`): pulls all three sources and stores each in both CSV and JSON
2. **Transform & clean** (`transform/clean_transform.py`): missing values, duplicates, date standardisation
3. **Analyze** (`notebooks/analysis.ipynb`): skill demand, salary distribution, interest over time, top news sources

## Design decisions

**Two storage formats.** CSV for quick tabular analysis and inspection; JSON (records/lines) to preserve nested, semi-structured content such as articles, and for feeding APIs or downstream models.

**Missing values: fill, don't drop.** `ai_keywords` and `ai_skills` were missing in 3,377 job records. Dropping them would have discarded a large part of the dataset, so they are labelled `"Not Specified"`. News articles missing an author or description are kept with `"Unknown"` / `"No Description"`: the article is still valid.

**Outliers kept on purpose.** Very high AI salaries can reflect real market conditions, so they were not removed without a domain reason; removing them would bias salary analysis.

**Duplicates & formats.** Every dataset is checked with `duplicated()` and de-duplicated; date fields are converted with `pd.to_datetime()`.

**Extraction challenges.** Google Trends rate-limits large keyword batches, so requests are limited to 5 keywords per call. NewsAPI was chosen over Reddit, which required extra API approval.

## Findings

- Google Trends shows interest in AI and ML jobs rising rapidly over time
- Deep learning is the most requested skill in the job postings, followed by NLP, ML and MLOps
- A small set of major international outlets produce most AI-related news coverage

**Limitations / next steps:** compare against national employment statistics for context; add statistical tests and regression for technical audiences, and a simpler executive dashboard for business audiences.

## Tech

Python, Pandas, pytrends, NewsAPI, Matplotlib, Seaborn, Jupyter

## Run

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
echo "NEWSAPI_KEY=your_key_here" > .env   # free key from newsapi.org

python run_pipeline.py                    # extract + load
python transform/clean_transform.py       # clean
jupyter notebook notebooks/analysis.ipynb # analyze
```
