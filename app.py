
import streamlit as st
import pandas as pd

# Configure the dashboard page
st.set_page_config(
    page_title="Flipkart Product Analytics",
    page_icon="🛒",
    layout="wide"
)

# Dashboard heading
st.title("🛒 Flipkart Product Analytics Dashboard")
st.caption("Product Analysis and Business Intelligence")

# Load cleaned dataset
@st.cache_data
def load_data():
    file_path = r"e:\D_Drive\It's My Folder\Personal\Data Science_GUVI\1st Project_Flipkart\Cleaned data\flipkart_products_cleaned.csv"
    df = pd.read_csv(file_path)
    return df

df = load_data()

# Key business metrics
st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Products", f"{len(df):,}")

with col2:
    st.metric("Average Rating", f"{df['rating'].mean():.2f} / 5")

with col3:
    st.metric("Total Brands", df["brand"].nunique())

with col4:
    st.metric("Total Sellers", df["seller_name"].nunique())

st.subheader("Filter Products")

# Category Filter
selected_category = st.selectbox(
    "Select Category",
    ["All"] + sorted(df["category"].dropna().unique().tolist()),
    key="category_filter"
)

# Brand Filter
selected_brand = st.selectbox(
    "Select Brand",
    ["All"] + sorted(df["brand"].dropna().unique().tolist()),
    key="brand_filter"
)


# Start with a separate copy of the original dataset
filtered_df = df.copy()

# Apply Category Filter
if selected_category != "All":
    filtered_df = filtered_df[filtered_df["category"] == selected_category]

# Apply Brand Filter
if selected_brand != "All":
    filtered_df = filtered_df[filtered_df["brand"] == selected_brand]

# Rating Filter
selected_rating = st.slider(
    "Minimum Rating",
    min_value=0.0,
    max_value=5.0,
    value=0.0,
    step=0.5,
    key="rating_filter"
)

if selected_rating > 0:
    filtered_df = filtered_df[filtered_df["rating"] >= selected_rating]

    # Discount Filter
selected_discount = st.slider(
    "Minimum Discount (%)",
    min_value=0,
    max_value=100,
    value=0,
    step=5,
    key="discount_filter"
)

if selected_discount > 0:
    filtered_df = filtered_df[
        filtered_df["discount_percentage"] >= selected_discount
    ]


# Display filtered products
st.subheader("Product Data Preview")

st.dataframe(
    filtered_df.head(10),
    use_container_width=True
)

st.write("Total products found:", len(filtered_df))


# Product Analysis Charts
st.subheader("Product Analysis")

col1, col2 = st.columns(2)

with col1:
    st.write("Products by Category")
    category_data = filtered_df["category"].value_counts()
    st.bar_chart(category_data)

with col2:
    st.write("Top 10 Brands")
    brand_data = (
        filtered_df["brand"]
        .value_counts()
        .head(10)
    )
    st.bar_chart(brand_data)

st.write("Average Rating by Category")
rating_data = (
    filtered_df.groupby("category")["rating"]
    .mean()
)
st.bar_chart(rating_data)


# Download Filtered Products
csv_data = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Filtered Products",
    data=csv_data,
    file_name="flipkart_filtered_products.csv",
    mime="text/csv"
)

