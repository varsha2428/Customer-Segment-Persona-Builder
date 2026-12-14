# Customer Segment Persona Builder

## Project Information

- Project ID: AI-58
- Project Title: Customer Segment Persona Builder
- Technology: Python, Streamlit, Pandas

## 1. Introduction

Customer Segment Persona Builder is a customer analytics application that analyses customer purchase data and divides customers into different segments using RFM analysis.

It helps businesses understand customer purchasing behaviour and develop targeted marketing campaigns.

## 2. Objectives

- Analyse customer purchase data.
- Calculate Recency, Frequency and Monetary values.
- Identify customer segments.
- Generate customer marketing personas.
- Recommend two campaign offers per segment.
- Generate promotional SMS messages.
- Display customer analytics through a dashboard.

## 3. Technologies Used

- Python
- Streamlit
- Pandas
- JSON
- Matplotlib (if used)

## 4. Customer Segmentation

The application identifies four segments:

1. Champions
2. Loyal
3. At Risk
4. Lost

## 5. RFM Analysis

Recency: How recently a customer purchased.

Frequency: How frequently a customer purchases.

Monetary: How much a customer spends.

## 6. Project Features

- CSV dataset upload and processing.
- Customer segmentation.
- Marketing persona generation.
- Campaign offer recommendations.
- Promotional SMS generation.
- Interactive analytics dashboard.

## 7. Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Install dependencies:

pip install -r requirements.txt

## 8. Run Application

streamlit run app.py

## 9. Dataset

Sample customer purchase data is stored in the data folder.

The sample dataset contains 200 customer records.

## 10. Privacy

Individual customer records are processed locally.

Only aggregated statistics should be used for external AI requests.

## 11. Current Implementation

The current persona and campaign generator uses predefined Python rules.

Generative AI integration is a planned enhancement.

## 12. Deployment

The application can be deployed using Streamlit Community Cloud.