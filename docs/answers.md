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


#                  ** Part 2: Transform, Clean, and Analyze **

# QUESTION#1
# (a) Cleaning Rationale: Justify your data cleaning decisions. Why were specific approaches chosen for handling missing data or outliers?
**ANSWER 1**
## For handling the missing values ,
 in our dataset we have columns ai_keywords and ai_skills which had a significant number of missing values (3377 records). Instead of dropping those rows, I filled them with a placeholder such as "Not Specified".
Because ,Dropping those rows would have removed a large portion of the dataset and reduced analytical power.

## In the News dataset,
 some very few articles had missing author or description. These were replaced with: "Unknown" for author "No Description" for description
Reason , News articles are still valid even if the author is missing. Filling the missing fields ensures consistency and prevents errors during analysis or visualization.

## For Handling Duplicates, 
I checked for duplicate records using:
duplicated().sum()
All three datasets showed 0 duplicate rows, so no removal was necessary.

## For Standardizing Data Formats,
I converted date columns like published_at using pd.to_datetime().

## For outliers,
I did not remove salary outliers because:
-->High salaries in AI roles may reflect real market conditions.
-->Removing them without domain justification could bias the results.
Instead, I preserved them for transparency.


# QUESTION#2
# (b) Visualization Insights: What key insights or patterns emerge from your visualizations? How do they relate to your chosen thematic domain?
# ANSWER 2
Refering to notebooks/analysis.ipynb, and TOP NEWS SOURCES,
we can see the trend related to AI NEWS sources and bar plot shows that certain worldwide news papers are writing articles about AI and how it changing the world

For temporal Google Trends over time, it is clearly mentioned that AI Jobs are increasing rapidly along with ML.

And lastly for categorical analysis for AI Skills in job postings,
Deep learning AI jobs are leading according to our dataset following NLP, ML, and MLOPps etc. 


# QUESTION# 3
# (c) Visualization Critique: What limitations exist in your current visualizations? How could they be improved for different audiences (technical vs. business stakeholders)?
# ANSWER 3

# 1: Limited Context
The visualizations focus only on my extracted dataset. They do not compare against broader labor market benchmarks.
Improvement:
Adding external data e.g national employment statistics would provide stronger contextual analysis.

# 2: Audience
For a technical audience:
More statistical metrics (correlation coefficient, regression analysis) could be added.
For a business audience:
Simpler visuals, Clear financial implications,Executive-style summary dashboards, Slides etc would be enough.
