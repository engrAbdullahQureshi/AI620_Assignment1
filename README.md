AI620 – Data Engineering Assignment 1 
Student Name: Abdullah Qureshi
Student ID: 25280074

#                       AI Labor Market Data Pipeline

This Assignment implements a complete Extract–Load–Transform–Analyze (ELTA) data pipeline focused on analyzing trends in the AI labor market.

The pipeline integrates multiple data sources to study:
-AI job demand
-AI skill requirements
-Salary patterns
-Public interest in AI-related roles


# Data Sources
The project integrates three heterogeneous data sources:
Kaggle AI Jobs Dataset (Structured Data)
Google Trends (Time-Series)
NewsAPI Articles ( Text Data)


# SETUP INSTRUCTION
# 1: clone my github repo :
git clone https://github.com/engrAbdullahQureshi/AI620_Assignment1.git 
cd AI620_Assignment1


# 2: create virtual environment 
python -m venv venv
venv\Scripts\activate


# 3: Install Dependency 
pip install -r requirements.txt


# 4: create .env file in root folder then save my: 
 NEWSAPI_KEY= your news api key (go newsapi, signup and copy your key)


# 5: To run pipeline :
python run_pipeline.py
It will handle:
EXTRACT -> LOAD -> STORE (Processed Data)


# 6: then run tranform/clean_transform.py
python transform/clean_transform.py


# 7: For Exploratory Data Analysis, run analysis notbook notebooks/analysis.py
Open the notebook:
notebooks/analysis.ipynb
Run all cells inside Jupyter or VS Code.


# 8: "Assignment Documentation"  (QUESTIONS & ANSWERS)
FOR Part 1 & Part 2 written answers:
go to docs/answers.md

There is also a report.pdf which contains executive summary of our assignment


# 9: for the run_pipleine architecture diagram , 
go to diagrams/PipeLine_Diagram.png


