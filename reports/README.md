\# Employee Engagement, Satisfaction \& Burnout Analysis



\## Project Overview



This project focuses on analyzing employee engagement, job satisfaction, burnout risk, and employee attrition through Python-based data analysis and an interactive Streamlit dashboard.



The objective is to identify important workforce patterns, understand factors associated with employee attrition, and present actionable insights that can support better employee engagement and retention strategies.



\## Project Objectives



\- Analyze employee attrition patterns.

\- Understand the relationship between overtime and attrition.

\- Compare attrition across departments and job roles.

\- Evaluate employee engagement levels.

\- Identify employees' burnout risk distribution.

\- Study job satisfaction and work-life balance indicators.

\- Present insights through an interactive dashboard.



\## Tools \& Technologies



\- Python

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- Plotly

\- Streamlit

\- Jupyter Notebook

\- Microsoft Excel



\## Dataset Overview



\- Total employee records: 1,470

\- Total columns: 31

\- Duplicate records: 0

\- Missing values: 0



The dataset includes employee demographics, department, job role, income, overtime, job satisfaction, work-life balance, years at company, and attrition information.



\## Key Findings



\- Overall employee attrition rate: 16.12%.

\- Employees working overtime showed a higher attrition rate (30.53%) than employees not working overtime (10.44%).

\- Sales Representatives had the highest attrition rate among job roles (39.76%).

\- Employees with high burnout risk showed a 47.69% attrition rate.

\- Average engagement index was 57.69.

\- Employees who left had lower average engagement scores than employees who stayed.



\## Dashboard Features



\- Employee attrition analysis.

\- Department-wise attrition analysis.

\- Job role-wise attrition analysis.

\- Employee engagement analysis.

\- Burnout risk distribution.

\- Interactive filters.

\- Visual charts and data exploration.

\- Dataset download functionality.



\## Project Structure



```text

Employee\_Engagement\_Analysis/

│

├── app/

│   ├── app.py

│   └── app\_original.py

│

├── data/

│   └── Original dataset files

│

├── notebooks/

│   └── Analysis notebooks

│

├── outputs/

│   ├── Employee\_Engagement\_Final\_Dataset.csv

│   ├── Employee\_Engagement\_Analysis\_Results.xlsx

│   └── Employee\_Analysis\_Charts.png

│

└── reports/

&#x20;   └── README.md

```



\## How to Run the Dashboard



1\. Install the required Python libraries.

2\. Open Command Prompt.

3\. Navigate to the project folder.

4\. Run:



```bash

py -m streamlit run app/app.py

```



\## Conclusion



The analysis highlights important patterns associated with employee engagement, satisfaction, burnout risk, and attrition. Overtime, job role, and burnout-risk indicators show notable differences in attrition rates.



The interactive dashboard makes these patterns easier to explore and understand, helping demonstrate how data analytics can support workforce-related decision-making.



\*\*Note:\*\* Engagement Index and Burnout Risk Level are project-defined analytical indicators, not clinically validated measures. Dataset provenance should be verified before presenting the data as actual Palo Alto Networks employee records.

