📊 DataFoundation: Media Content Analytics Platform

📌 Project Overview

DataFoundation is a cloud-based media analytics dashboard designed to analyze and visualize media performance data.

The system processes structured datasets related to:

🎥 YouTube Video Performance

📰 News Article Category Distribution

The project uses Google BigQuery for data storage and SQL-based analysis, and Streamlit to build an interactive visualization dashboard.

The main goal of the project is:

To transform raw media data into meaningful performance insights that support data-driven decision-making.

🎯 Problem Statement

In today’s digital world, massive amounts of media content are generated daily. However, raw data alone does not provide actionable insights.

Content creators and media analysts need answers to questions like:

Which videos are performing best?

Is high view count equal to high audience engagement?

Which news categories dominate the dataset?

How can structured data be converted into insights?

This project addresses that need by building a structured analytics pipeline.

🧠 Project Objectives

Store structured media data in a scalable cloud environment.

Analyze performance metrics using SQL queries.

Calculate meaningful KPIs such as:

Total Views

Engagement Rate

Category Distribution

Visualize insights using an interactive dashboard.

Provide clear data-driven observations instead of assumptions.

🏗 System Architecture
1️⃣ Data Storage Layer – Google BigQuery

All datasets are stored in BigQuery tables:

dim_video – contains video metadata (title, published date, etc.)

fact_video_metrics – contains views, likes, comments, engagement rate

News dataset table – contains article categories

BigQuery is used because:

It handles structured data efficiently

It supports large-scale SQL analytics

It provides cloud scalability

2️⃣ Data Processing Layer – SQL

SQL queries are used to:

Join video metadata with metrics

Sort videos by views

Calculate engagement rate

Count articles per category

Aggregate performance metrics

Example logic used:

ORDER BY views DESC → Identifies top-performing content

GROUP BY category → Finds category distribution

SUM() and AVG() → Calculate KPIs

3️⃣ Visualization Layer – Streamlit + Altair

Streamlit is used to build an interactive dashboard.

The dashboard contains:

KPI Cards

Bar Charts

Pie Charts

Data Tables

Altair is used for creating visual representations of:

Video ranking

Engagement distribution

Category counts

📊 Dashboard Explanation
🔹 Section 1: YouTube Analytics

This section analyzes YouTube video performance.

KPIs Displayed:

Total Views

Average Engagement Rate

Total Videos Analyzed

Charts:

Top 5 Videos by Views (Bar Chart)
Identifies the highest-performing videos in the dataset.

Engagement Distribution (Pie Chart)
Shows how audience interaction varies across videos.

Video Metrics Table
Displays raw data for transparency and detailed review.

Insight Generated:

The dashboard identifies which videos perform best based on view count and compares engagement quality.

Important clarification:

The term “best” refers to performance within the dataset, not globally across YouTube.

🔹 Section 2: News Category Analytics

This section analyzes article distribution by category.

KPIs:

Total Articles

Unique Categories

Charts:

Articles by Category (Bar Chart)
Shows how many articles belong to each category.

Category Distribution (Pie Chart)
Visualizes proportion of each category.

Insight Generated:

Identifies dominant topics and content trends within the dataset.

🔄 Data Flow

Raw media data is stored in BigQuery tables.

SQL queries extract aggregated insights.

Streamlit fetches query results using BigQuery client.

Visualizations present performance metrics in dashboard form.

💻 Technology Stack

Python

Streamlit

Google BigQuery

SQL

Altair

Google Cloud Client Library

📈 Key Analytical Concepts Used

Data Aggregation

Sorting & Ranking

KPI Calculation

Engagement Rate Analysis

Category Distribution Analysis

Cloud-based Data Warehousing

🎓 Academic Value

This project demonstrates:

Cloud data integration

SQL-based analytics

Dashboard development

Data visualization principles

Practical implementation of media analytics concepts

It simulates how real-world media companies analyze content performance.

🚀 Future Improvements

The system can be enhanced by adding:

Year-wise or monthly trend analysis

Category-based engagement comparison

Filtering options

Predictive analytics

Real-time API integration

🏁 Conclusion

DataFoundation successfully demonstrates how structured media data can be:

Stored in a cloud warehouse

Analyzed using SQL

Converted into performance metrics

Visualized through an interactive dashboard

The project emphasizes the importance of data-driven decision-making in digital media analytics.