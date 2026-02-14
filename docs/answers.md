#                **Part 1: Extract and Load (EL) Implementation**


# QUESTION#1
# (a) Data Heterogeneity: Explain how your chosen data sources represent different data types (structured, semi-structured, unstructured).Provide concrete examples from your extracted data.

**ANSWER 1**: So basically in this assignment , as instructed I used 3 diffferent data sources: 
1: Kaggle Jobs Dataset ( which is "Structured Data"):
This dataset is fully structured (because of .csv), with clearly defined columns such as job_title, salary_usd, and ai_skills. Each row represents a single job posting, making it easy to perform tabular operations like filtering, grouping, and aggregating.

2: Google Trends Data (Time-Series / Semi-Structured Data):
The Google Trends dataset is semi-structured because it is organized by dates, but each column represents a keyword's normalized search interest

3: NewsAPI Articles (Unstructured / Semi-Structured Data):
The news dataset is mostly unstructured text data, containing articles' title, description, and content. It also includes structured metadata like published_at and source. This combination makes it semi-structured:


# QUESTION#2
# (b) Extraction Challenges: Discuss specific technical or practical challenges encountered while accessing different data sources (rate limits,authentication, data format inconsistencies, etc.).
**ANSWER 2**: 
While extracting data, I encountered several technical challenges:

Kaggle Dataset:
Challenge: In kaggle , it is very hard to find which dataset is alligned with our AI Job market, so I researched each datset , explore it , checked their columns, and in this way, choosd the best one.

Google Trends:
 Google Trends has rate limits on requests. Large keyword lists sometimes caused temporary blocking.
Solution: I limited requests to 5 keywords per call and normalized the interest values to scale from 0–100.

NEWSAPI: 
Instead of reddit, which required permissions and verification, I used NewsAPI key for my results which helped alot.


# QUESTION#3
# (c) Storage Justification: Explain why storing data in multiple formats (CSV, JSON) is valuable in a data engineering context. When would you choose one format over another?

**ANSWER 3**
The extracted data is stored in both CSV and JSON formats. CSV is good for human readability, tabular analysis, and quick inspection of job salaries or AI skills as I did during my assignment which helped alot. JSON preserves nested/semi-structured data, such as articles with title, description, and content. Using both provides flexibility: CSV for analytics, JSON for APIs or AI model processing.


