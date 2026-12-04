
# Flipkart Product Analytics & Business Intelligence Dashboard

## Project Overview
I developed this project to analyse Flipkart product data and understand how product prices, discounts, ratings, categories and sellers can be explored using data analytics. I used Python and Pandas for data cleaning, MySQL for storing the data, SQL for business queries, and Streamlit to build an interactive dashboard.

## What I Aimed to Achieve
- Clean and transform product, category, and seller datasets.
- Perform exploratory data analysis (EDA).
- Store structured datasets in MySQL.
- Execute SQL queries to answer business questions.
- Build an interactive multi-page Streamlit dashboard.
- Analyse products, categories, brands, pricing, discounts, and sellers.

## Technologies Used
| Technology | Purpose |
|---|---|
| Python | Data processing and application development |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical operations |
| MySQL | Database storage and retrieval |
| SQL | Business queries and analysis |
| Streamlit | Interactive dashboard |
| Matplotlib / Seaborn | Data visualisation |

## Project Structure
```text
Flipkart Project/
│
├── app.py
├── Flipkart_Project_Final.ipynb
├── requirements.txt
├── flipkart_products_cleaned.csv
├── flipkart_categories_cleaned.csv
├── flipkart_sellers_cleaned.csv
├── flipkart_project SQL_queries.sql
└── README.md
```

## Dashboard Features
After completing the data preparation and database work, I created a Streamlit dashboard with six sections to explore different aspects of the Flipkart product data.

1. **Business Overview** – KPI cards, product preview, and key business insights.
2. **Product Analysis** – Product records and rating-category distribution.
3. **Category & Brand Analysis** – Category distribution, top brands, and average ratings.
4. **Pricing & Discount Analysis** – Retail prices, discount prices, and discount distribution.
5. **Seller Analysis** – Seller-wise product counts, ratings, and discounts.
6. **SQL Query Results** – Interactive execution and display of SQL business queries.

### Dynamic Filters
- Category
- Sub-category
- Brand
- Seller
- Minimum rating
- Discount price range
- Discount percentage range

The dashboard retrieves product records from MySQL and supports filtered data downloads.

## MySQL Database

Database name: `flipkart_analytics`

Main dashboard table: `flipkart_products`

Additional project tables:
- `flipkart_categories`
- `flipkart_sellers`

MySQL credentials are configured locally using Streamlit secrets and are not included in this repository. 

I loaded the cleaned datasets into MySQL. The flipkart_products table is the main data source for the Streamlit dashboard, while flipkart_categories and flipkart_sellers contain additional project data.

## Installation and Execution

### 1. Clone the repository
```bash
git clone https://github.com/niketshinde-tech/Flipkart-Product-Analysis.git
cd Flipkart-Product-Analysis
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure MySQL
Create the database and import the project tables into MySQL.

Create `.streamlit/secrets.toml` locally:

```toml
[mysql]
host = "127.0.0.1"
port = 3306
user = "root"
password = "YOUR_MYSQL_PASSWORD"
database = "flipkart_analytics"
```

### 4. Run the dashboard
```bash
streamlit run app.py
```

## Deliverables
- Cleaned datasets
- Exploratory data analysis notebook
- MySQL database and SQL business queries
- Interactive multi-page Streamlit dashboard
- Project documentation

## Conclusion
Working on this project gave me practical experience in handling real-world product data. I learned how to clean datasets using Pandas, perform analysis with SQL, connect MySQL with Python, and present the results through a Streamlit dashboard. This project helped me understand how different data analytics tools work together in a complete project.
