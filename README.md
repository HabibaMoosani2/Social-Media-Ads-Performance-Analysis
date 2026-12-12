# SOCIAL MEDIA ADS PERFORMANCE ANALYSIS

                             # GROUP MEMBERS
                               1. Habiba Moosani
                               2. Amna Faheem
                               3. Zehra Mubeen

## 1. Project Overview

Social Media Ads Performance Analysis is a Python-based project that analyzes advertising campaign performance across different platforms and campaign types.

The project helps identify which advertising platforms and campaign types perform better based on clicks, impressions, Click-Through Rate (CTR), conversion rate, and Return on Investment (ROI).

The main purpose is to help businesses understand their advertising performance and identify areas that need improvement.

## 2. Project Objectives

- Analyze advertising campaign performance across different platforms.
- Compare different advertising campaign types.
- Evaluate clicks, impressions, CTR, conversion rate, and ROI.
- Identify high-performing and low-performing campaigns.
- Present campaign performance through visual charts.
- Provide recommendations based on the analysis.

## 3. Technologies Used

- Python
- CSV Module
- Matplotlib
- Visual Studio Code
- GitHub

## 4. Dataset Description

The project uses a sample dataset containing 100 advertising campaigns and 16 original columns.

The dataset includes:

- Campaign_ID
- Company
- Campaign_Type
- Target_Audience
- Duration
- Channel_Used
- Conversion_Rate
- Acquisition_Cost
- ROI
- Location
- Language
- Clicks
- Impressions
- Engagement_Score
- Customer_Segment
- Date

## 5. Project Structure

| File Name | Description |
|---|---|
| main.py | Runs the complete project and connects all modules. |
| data_loader.py | Loads the campaign dataset. |
| data_cleaning.py | Cleans the data and checks data quality. |
| calculations.py | Calculates additional performance metrics. |
| analysis.py | Performs platform-wise and campaign-type analysis. |
| visualization.py | Creates performance charts. |
| report.py | Generates the final text report. |
| requirements.txt | Contains required Python libraries. |

## 6. Data Cleaning and Preparation

Before performing analysis, the dataset goes through a data cleaning process.

The cleaning process includes:

- Checking missing values.
- Checking duplicate campaign IDs.
- Converting numeric columns into appropriate data types.
- Removing unnecessary spaces.
- Standardizing duration and acquisition cost values.

The sample dataset contained no missing values or duplicate campaign IDs.

## 7. Performance Metrics

The project uses the following performance metrics:

### Click-Through Rate (CTR)

CTR measures the percentage of impressions that resulted in clicks.

Formula:

`CTR = (Clicks / Impressions) × 100`

### Estimated Cost Per Click (CPC)

Estimated CPC is calculated by dividing acquisition cost by clicks.

Formula:

`Estimated CPC = Acquisition Cost / Clicks`

Note: This is an estimate based on the available dataset and is not actual advertising spend per click.

### Conversion Rate

Conversion rate measures the percentage of users who completed the desired action. The values are provided in the original dataset and converted into percentage format for analysis.

### Return on Investment (ROI)

ROI values are provided in the original dataset and used to compare the performance of different campaigns and platforms.

## 8. Data Analysis

The project performs two main types of analysis.

### 8.1 Platform-Wise Analysis

This analysis compares advertising performance across the following platforms:

- Facebook
- Instagram
- YouTube
- Google Ads
- Email
- Website

It helps identify which platforms have higher average ROI and how their advertising performance differs.

### 8.2 Campaign-Type-Wise Analysis

This analysis compares the following campaign types:

- Influencer
- Display
- Search
- Social Media
- Email

The comparison includes clicks, impressions, CTR, conversion rate, acquisition cost, and average ROI.

## 9. Data Visualization

The project generates four visualizations:

1. Platform ROI Comparison
2. Campaign Type ROI Comparison
3. Platform CTR Comparison
4. Campaign Type Conversion Rate Comparison

These charts make it easier to understand differences in campaign performance.

## 10. Project Results and Findings

Based on the analysis of the 100-record sample dataset:

- Facebook recorded the highest average platform ROI of 5.81.
- Instagram recorded the lowest average platform ROI of 4.01.
- Influencer campaigns recorded the highest average campaign-type ROI of 5.43.
- Email campaigns recorded the highest average campaign-type CTR of 10.96%.
- Influencer campaigns recorded the highest average conversion rate of 8.76%.

### Overall Campaign Statistics

- Total Campaigns: 100
- Total Clicks: 51,099
- Total Impressions: 560,625
- Total Acquisition Cost: 1,268,459
- Average Conversion Rate: 7.98%
- Average ROI: 5.17

## 11. Recommendations

Based on the findings, the following recommendations are suggested:

- Review Facebook campaigns to understand their higher average ROI.
- Study successful Influencer campaigns.
- Review low-performing campaigns to identify possible improvement areas.
- Evaluate target audiences, advertising channels, campaign duration, and acquisition costs.
- Test campaign improvements on a small budget before increasing advertising spending.

## 12. How to Run the Project

### Step 1: Install Python

Make sure Python is installed on your computer.

### Step 2: Install Required Libraries

Open the terminal in the project folder and run:

`pip install -r requirements.txt`

### Step 3: Run the Main File

Execute the following command:

`python main.py`

The main file runs the complete project, including data loading, cleaning, calculations, analysis, visualization, and report generation.

## 13. Project Outputs

After successful execution, the project generates:

- cleaned_campaign_data.csv
- platform_analysis.csv
- campaign_type_analysis.csv
- platform_roi_chart.png
- campaign_type_roi_chart.png
- platform_ctr_chart.png
- campaign_type_conversion_chart.png
- final_report.txt

## 14. Conclusion

This project provides an overview of advertising campaign performance across different platforms and campaign types.

Through data cleaning, calculations, analysis, and visualization, the project identifies performance differences and highlights areas where businesses can improve their advertising campaigns.

The findings can help businesses make more informed decisions about their advertising strategies.

---

