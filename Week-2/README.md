# Week 2: Data Collection, Cleaning & Exploratory Data Analysis

## E-Commerce Data Science Internship

This project is part of Week 2 of my Data Science Analyst – E-Commerce internship.

The objective of this task is to demonstrate a complete data handling workflow for e-commerce analytics, including data collection, data cleaning, data quality validation, and exploratory data analysis (EDA).

## Objectives

- Identify reliable public e-commerce datasets
- Understand data sources and acquisition methods
- Identify variables and their business meaning
- Handle missing values
- Detect and investigate outliers
- Check duplicate records
- Convert and validate data types
- Perform normalization and standardization where appropriate
- Conduct exploratory data analysis
- Generate meaningful visualizations
- Identify initial business insights
- Document the complete data-handling process

## Dataset

### Brazilian E-Commerce Public Dataset by Olist

The project uses the Brazilian E-Commerce Public Dataset by Olist.

The dataset contains approximately 100,000 orders from 2016 to 2018 and includes information about:

- Orders
- Customers
- Products
- Sellers
- Payments
- Reviews
- Delivery
- Product categories
- Customer locations

Dataset Source:

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## Data Processing Workflow

Data Collection  
↓  
Data Understanding  
↓  
Data Profiling  
↓  
Data Cleaning  
↓  
Missing Value Treatment  
↓  
Duplicate Detection  
↓  
Outlier Detection  
↓  
Data Type Conversion  
↓  
Consistency Validation  
↓  
Exploratory Data Analysis  
↓  
Visualization  
↓  
Business Insights

## Data Cleaning

The cleaning process includes:

- Missing value analysis
- Duplicate detection
- Outlier detection
- Data type conversion
- Date/time cleaning
- Data consistency checking
- Normalization and standardization where required

Missing values are handled according to their business meaning rather than automatically replacing every missing value.

Outliers are investigated using statistical methods such as the IQR method, box plots, and histograms.

## Exploratory Data Analysis

EDA includes:

- Order volume analysis
- Monthly sales trends
- Product category analysis
- Payment method analysis
- Delivery performance
- Customer review analysis
- Geographic analysis
- Price distribution
- Freight analysis

## Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- GitHub

## Project Structure

```text
Week-2/
│
├── README.md
├── report/
├── notebooks/
├── src/
├── outputs/
└── data/
