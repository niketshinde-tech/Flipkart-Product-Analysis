
# Flipkart Product Analytics & Business Intelligence Dashboard

## Project Overview
An end-to-end product analytics and business intelligence project using Python, Pandas, MySQL, SQL, and Streamlit to explore Flipkart product data and generate business insights.

## Objectives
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
├── requirements.txt
├── flipkart_products_cleaned.csv
├── flipkart_categories_cleaned.csv
├── flipkart_sellers_cleaned.csv
├── flipkart_business_queries.sql
└── README.md
```

## Dashboard Features

The Streamlit dashboard includes six sections:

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

MySQL credentials are configured locally using Streamlit secrets. Credentials are not included in this repository.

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

Replace the password placeholder with your own local MySQL password.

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
This project demonstrates an end-to-end product analytics workflow, from data preparation and SQL-based analysis to an interactive business intelligence dashboard. It helps explore product performance, brand and category trends, pricing, discounts, and seller performance.
