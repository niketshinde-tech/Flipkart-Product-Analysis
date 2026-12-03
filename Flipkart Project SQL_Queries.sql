SELECT
    category,
    COUNT(*) AS total_products
FROM flipkart_products
GROUP BY category
ORDER BY total_products DESC;

SELECT
    MIN(retail_price) AS minimum_price,
    MAX(retail_price) AS maximum_price,
    AVG(retail_price) AS average_price
FROM flipkart_products;

SELECT
    MIN(discount_percentage) AS minimum_discount,
    MAX(discount_percentage) AS maximum_discount,
    AVG(discount_percentage) AS average_discount
FROM flipkart_products;

SELECT COUNT(*) AS negative_discount_count
FROM flipkart_products
WHERE discount_percentage < 0;

-- Products with calculated discount percentage greater than 30%

SELECT
    product_name,
    brand,
    retail_price,
    discount_price,
    discount_percentage
FROM flipkart_products
WHERE discount_percentage > 30
ORDER BY discount_percentage DESC;


-- Products with customer rating of 4.0 or higher

SELECT
    product_name,
    brand,
    category,
    rating,
    num_reviews
FROM flipkart_products
WHERE rating >= 4.0
ORDER BY rating DESC;


--  Number of product listings in each category and subcategory

SELECT
    category,
    sub_category,
    COUNT(*) AS total_products
FROM flipkart_products
GROUP BY category, sub_category
ORDER BY category, sub_category;


--  Average calculated discount percentage for each category

SELECT
    category,
    ROUND(AVG(discount_percentage), 2) AS average_discount
FROM flipkart_products
GROUP BY category
ORDER BY average_discount DESC;


--  Categories having more than 100 product listings

SELECT
    category,
    COUNT(*) AS total_products
FROM flipkart_products
GROUP BY category
HAVING COUNT(*) > 100;


--  Brands having more than 10 product listings

SELECT
    brand,
    COUNT(*) AS total_products
FROM flipkart_products
GROUP BY brand
HAVING COUNT(*) > 10
ORDER BY total_products DESC;


--  Top 10 products with the highest calculated discount percentage

SELECT
    product_name,
    brand,
    retail_price,
    discount_price,
    discount_percentage
FROM flipkart_products
ORDER BY discount_percentage DESC
LIMIT 10;


--  Compare sellers by average product rating and total customer review count

SELECT
    seller_name,
    COUNT(*) AS total_listings,
    ROUND(AVG(rating), 2) AS average_product_rating,
    SUM(num_reviews) AS total_customer_reviews
FROM flipkart_sellers
GROUP BY seller_name
ORDER BY average_product_rating DESC;


-- Sellers whose listed products have more than 10,000 customer reviews in total

SELECT
    seller_name,
    SUM(num_reviews) AS total_customer_reviews
FROM flipkart_sellers
GROUP BY seller_name
HAVING SUM(num_reviews) > 10000
ORDER BY total_customer_reviews DESC;


--  Products whose discount price is higher than the average discount price

SELECT
    product_name,
    brand,
    discount_price
FROM flipkart_products
WHERE discount_price > (
    SELECT AVG(discount_price)
    FROM flipkart_products
)
ORDER BY discount_price DESC;


--  Combine records from multiple product tables using UNION ALL

SELECT
    product_name,
    category,
    sub_category,
    brand,
    retail_price,
    discount_price,
    discount_percentage,
    rating,
    num_reviews,
    seller_name,
    stock_status
FROM flipkart_products

UNION ALL

SELECT
    product_name,
    category,
    sub_category,
    brand,
    retail_price,
    discount_price,
    discount_percentage,
    rating,
    num_reviews,
    NULL AS seller_name,
    NULL AS stock_status
FROM flipkart_categories

UNION ALL

SELECT
    product_name,
    NULL AS category,
    NULL AS sub_category,
    NULL AS brand,
    NULL AS retail_price,
    NULL AS discount_price,
    NULL AS discount_percentage,
    rating,
    num_reviews,
    seller_name,
    stock_status
FROM flipkart_sellers;


--  Create a seller-summary view

CREATE OR REPLACE VIEW seller_summary AS
SELECT
    seller_name,
    ROUND(AVG(rating), 2) AS average_product_rating,
    SUM(num_reviews) AS total_customer_reviews
FROM flipkart_sellers
GROUP BY seller_name;


--  Join seller summary with product listings

SELECT
    p.product_name,
    p.rating AS product_rating,
    p.num_reviews,
    p.stock_status,
    s.average_product_rating,
    s.total_customer_reviews
FROM flipkart_sellers p
JOIN seller_summary 
    ON p.seller_name = s.seller_name;
