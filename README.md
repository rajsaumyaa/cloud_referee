# Cloud Referee ⚖️

Cloud Referee is a decision-support tool that helps users choose between
**AWS EC2** and **AWS Lambda** by comparing options and explaining trade-offs.

## Problem
Choosing the right cloud service is difficult because multiple constraints
such as cost, scalability, workload type, and team size must be considered.

## Solution
This Streamlit-based tool collects user requirements and provides:
- Side-by-side comparison of EC2 and Lambda
- Explanation of trade-offs
- A recommendation with reasoning

## How It Works
The tool applies simple rule-based logic to evaluate both services
based on the user’s constraints.

## Role of Kiro
Kiro was used to identify key trade-offs between EC2 and Lambda and
to convert qualitative comparisons into structured decision logic,
significantly accelerating development.

## How to Run
```bash
pip install -r requirements.txt
streamlit run app.py
