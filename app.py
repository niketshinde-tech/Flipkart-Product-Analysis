
import streamlit as st
import pandas as pd
import mysql.connector

st.set_page_config(
    page_title="Flipkart Product Analytics",
    page_icon="🛒",
    layout="wide"
)

# Connect to MySQL and load product data
@st.cache_data(ttl=300)
def load_data():
    connection = mysql.connector.connect(
        host=st.secrets["mysql"]["host"],
        port=st.secrets["mysql"]["port"],
        user=st.secrets["mysql"]["user"],
        password=st.secrets["mysql"]["password"],
        database=st.secrets["mysql"]["database"],
        connection_timeout=5,
        use_pure=True
    )
    try:
        return pd.read_sql("SELECT * FROM flipkart_products", connection)
    finally:
        connection.close()


df = load_data()

st.title("🛒 Flipkart Product Analytics Dashboard")
st.caption("Product Analysis and Business Intelligence")

# Multi-page navigation
page = st.sidebar.radio(
    "Navigate Dashboard",
    [
        "Business Overview",
        "Product Analysis",
        "Category & Brand Analysis",
        "Pricing & Discount Analysis",
        "Seller Analysis",
        "SQL Query Results"
    ]
)

# Dynamic filters
st.sidebar.header("Product Filters")

def get_options(column):
    return ["All"] + sorted(
        df[column].dropna().astype(str).unique().tolist()
    )

category = st.sidebar.selectbox("Category", get_options("category"))
subcategory = st.sidebar.selectbox("Sub-category", get_options("sub_category"))
brand = st.sidebar.selectbox("Brand", get_options("brand"))
seller = st.sidebar.selectbox("Seller", get_options("seller_name"))

rating = st.sidebar.slider(
    "Minimum Rating", 0.0, 5.0, 0.0, 0.5
)

price_min = float(df["discount_price"].min())
price_max = float(df["discount_price"].max())

price_range = st.sidebar.slider(
    "Discount Price Range",
    min_value=price_min,
    max_value=price_max,
    value=(price_min, price_max)
)

discount_min = float(df["discount_percentage"].min())
discount_max = float(df["discount_percentage"].max())

discount_range = st.sidebar.slider(
    "Discount Percentage Range",
    min_value=discount_min,
    max_value=discount_max,
    value=(discount_min, discount_max)
)

# Apply filters
filtered = df.copy()

if category != "All":
    filtered = filtered[filtered["category"].astype(str) == category]

if subcategory != "All":
    filtered = filtered[filtered["sub_category"].astype(str) == subcategory]

if brand != "All":
    filtered = filtered[filtered["brand"].astype(str) == brand]

if seller != "All":
    filtered = filtered[filtered["seller_name"].astype(str) == seller]

filtered = filtered[
    (filtered["rating"] >= rating)
    & (filtered["discount_price"].between(*price_range))
    & (filtered["discount_percentage"].between(*discount_range))
]

st.sidebar.caption(f"Matching products: {len(filtered):,}")

# PAGE 1: Business Overview
if page == "Business Overview":
    st.header("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Products", f"{len(filtered):,}")
    col2.metric(
        "Average Rating",
        f"{filtered['rating'].mean():.2f}" if len(filtered) else "N/A"
    )
    col3.metric("Total Brands", filtered["brand"].nunique())
    col4.metric("Total Sellers", filtered["seller_name"].nunique())

    st.subheader("Product Data Preview")
    st.dataframe(filtered.head(100), width="stretch")

    st.subheader("Key Business Insights")

    if len(filtered) > 0:
        st.write(
            "Leading Category:",
            filtered["category"].value_counts().idxmax()
        )
        st.write(
            "Leading Brand:",
            filtered["brand"].value_counts().idxmax()
        )
        st.write(
            "Average Discount:",
            f"{filtered['discount_percentage'].mean():.2f}%"
        )
    else:
        st.info("No products match the selected filters.")

# PAGE 2: Product Analysis
elif page == "Product Analysis":
    st.header("Product Analysis")

    st.metric("Products Found", f"{len(filtered):,}")
    st.dataframe(filtered, width="stretch")

    st.subheader("Rating Category Distribution")
    st.bar_chart(filtered["rating_category"].value_counts())

# PAGE 3: Category and Brand Analysis
elif page == "Category & Brand Analysis":
    st.header("Category & Brand Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Products by Category")
        st.bar_chart(filtered["category"].value_counts())

    with col2:
        st.subheader("Top 10 Brands")
        st.bar_chart(filtered["brand"].value_counts().head(10))

    st.subheader("Average Rating by Category")
    st.bar_chart(filtered.groupby("category")["rating"].mean())

# PAGE 4: Pricing and Discount Analysis
elif page == "Pricing & Discount Analysis":
    st.header("Pricing & Discount Analysis")

    col1, col2 = st.columns(2)

    col1.metric(
        "Average Retail Price",
        f"₹{filtered['retail_price'].mean():,.2f}" if len(filtered) else "N/A"
    )

    col2.metric(
        "Average Discount",
        f"{filtered['discount_percentage'].mean():.2f}%"
        if len(filtered) else "N/A"
    )

    st.subheader("Discount Distribution")
    st.bar_chart(
        filtered["discount_percentage"].value_counts().sort_index()
    )

    st.subheader("Retail Price vs Discount Price")

    st.dataframe(
        filtered[
            ["product_name", "retail_price",
             "discount_price", "discount_percentage"]
        ].head(100),
        width="stretch"
    )

# PAGE 5: Seller Analysis
elif page == "Seller Analysis":
    st.header("Seller Analysis")

    seller_summary = (
        filtered.groupby("seller_name")
        .agg(
            Product_Count=("product_id", "count"),
            Average_Rating=("rating", "mean"),
            Average_Discount=("discount_percentage", "mean")
        )
        .reset_index()
        .sort_values("Product_Count", ascending=False)
    )

    st.dataframe(seller_summary, width="stretch")

    st.subheader("Products by Seller")
    st.bar_chart(
        seller_summary.set_index("seller_name")["Product_Count"]
    )

# PAGE 6: SQL Query Results
elif page == "SQL Query Results":
    st.header("SQL Query Results")

    queries = {
        "Products by Category":
            "SELECT category, COUNT(*) AS total_products "
            "FROM flipkart_products GROUP BY category",

        "Top 10 Brands":
            "SELECT brand, COUNT(*) AS total_products "
            "FROM flipkart_products GROUP BY brand "
            "ORDER BY total_products DESC LIMIT 10",

        "Seller Performance":
            "SELECT seller_name, COUNT(*) AS total_products, "
            "ROUND(AVG(rating),2) AS avg_rating "
            "FROM flipkart_products GROUP BY seller_name "
            "ORDER BY total_products DESC",

        "Average Rating by Category":
            "SELECT category, ROUND(AVG(rating),2) AS average_rating "
            "FROM flipkart_products GROUP BY category"
    }

    selected_query = st.selectbox(
        "Choose SQL Analysis", list(queries.keys())
    )

    if st.button("Run SQL Query"):
        connection = mysql.connector.connect(
            host=st.secrets["mysql"]["host"],
            port=st.secrets["mysql"]["port"],
            user=st.secrets["mysql"]["user"],
            password=st.secrets["mysql"]["password"],
            database=st.secrets["mysql"]["database"],
            connection_timeout=5,
            use_pure=True
        )

        try:
            result = pd.read_sql(queries[selected_query], connection)
            st.dataframe(result, width="stretch")
        finally:
            connection.close()

# Download filtered data
st.sidebar.download_button(
    "Download Filtered Products",
    data=filtered.to_csv(index=False),
    file_name="flipkart_filtered_products.csv",
    mime="text/csv"
)
