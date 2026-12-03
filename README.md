# Flipkart Product Analytics & Business Intelligence Dashboard

## Project Overview

This project analyses Flipkart product listings to understand product categories, brands, pricing, discounts, customer ratings, reviews and seller listings.

The project uses Python, Pandas, MySQL, SQL, Seaborn, Matplotlib and Streamlit to perform data cleaning, exploratory data analysis, business queries and interactive data exploration.

## Objectives

- Understand and clean the supplied Flipkart datasets.
- Analyse product pricing, discounts, ratings and reviews.
- Store structured data in a MySQL database.
- Answer business questions using SQL queries.
- Build an interactive Streamlit dashboard.
- Identify useful business insights through data visualisation.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and data processing |
| Pandas | Data loading, cleaning and analysis |
| NumPy | Conditional data operations |
| MySQL | Relational database and table storage |
| SQL | Business analysis and querying |
| Streamlit | Interactive dashboard |
| Seaborn and Matplotlib | Exploratory data visualisation |
| Jupyter Notebook | Data analysis and documentation |
| GitHub | Project version control and sharing |

## Datasets

The project uses three cleaned datasets:

| Dataset | Description |
|---|---|
| `flipkart_products_cleaned.csv` | Product details, pricing, discounts, ratings and reviews |
| `flipkart_categories_cleaned.csv` | Category and subcategory information |
| `flipkart_sellers_cleaned.csv` | Seller listing information |

## Project Workflow

### Phase 1: Data Understanding

- Loaded datasets using Pandas.
- Examined dataset shape, columns and data types.
- Identified missing values, duplicates and inconsistencies.
- Explored relationships among product attributes.

### Phase 2: Data Cleaning and Preprocessing

- Handled missing retail prices and ratings using subcategory-wise medians.
- Recalculated discount amount, discount percentage and price difference.
- Created rating categories and discount ranges.
- Standardised text and column names.
- Validated and exported cleaned datasets.

### Phase 3: Database Design and SQL Table Creation

- Created a MySQL database named `flipkart_analytics`.
- Created product, category and seller tables.
- Imported cleaned datasets into MySQL.
- Verified imported record counts.

### Phase 4: SQL Analysis

- Performed aggregate analysis using `COUNT`, `AVG`, `MIN` and `MAX`.
- Used `WHERE`, `GROUP BY`, `ORDER BY` and `HAVING`.
- Applied subqueries and `UNION ALL`.
- Created a seller-summary view and performed a `JOIN`.
- Answered 15 business questions.

### Phase 5: Streamlit Dashboard

- Developed an interactive dashboard.
- Added category, brand, rating and discount filters.
- Displayed KPI metrics and product records.
- Created product analysis charts.
- Added filtered product CSV download functionality.

### Phase 6: Visualisation and Business Insights

- Created exploratory charts using Seaborn and Matplotlib.
- Analysed category, brand, discount, rating and seller-listing patterns.
- Interpreted findings to support business understanding.

## Key Dashboard Features

- Dynamic product filtering.
- KPI cards.
- Product data preview.
- Products by category chart.
- Top brands chart.
- Average rating by category chart.
- Download filtered product data as CSV.

## SQL Files

The SQL business queries are provided in:

`Flipkart Project SQL_Queries.sql`

The script contains the business queries and seller-summary view developed for the project.

## How to Run the Streamlit Dashboard

**Step 1: Clone or download this repository.**

**Step 2: Install the required libraries.**

```bash
pip install -r requirements.txt

**Step 3: Run the application.**

```bash
python -m streamlit run app.py
