from sqlalchemy import create_engine, text

def create_schema(user, password, host, port, db):
    engine = create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}")
    schema = """
    DROP TABLE IF EXISTS fact_sales;
    DROP TABLE IF EXISTS dim_customers;
    DROP TABLE IF EXISTS dim_products;

    CREATE TABLE dim_customers(
    customer_id INT PRIMARY KEY,
    location TEXT NOT NULL
    );

    CREATE TABLE dim_products(
    product_id TEXT PRIMARY KEY,
    product_name TEXT NOT NULL,
    cost_price DECIMAL(10, 2) NOT NULL,
    sale_price DECIMAL(10, 2) NOT NULL
    );

    CREATE TABLE fact_sales(
    transaction_id TEXT NOT NULL,
    customer_id INT, 
    product_id TEXT,
    sale_date TIMESTAMP,
    quantity INT,
    total_sale DECIMAL(10, 2),
    PRIMARY KEY (transaction_id, product_id, customer_id),
    FOREIGN KEY(product_id) REFERENCES dim_products(product_id),
    FOREIGN KEY (customer_id) REFERENCES dim_customers(customer_id)
    )
    """

    with engine.connect() as conn:
        conn.execute(text(schema))
        conn.commit()
    
    print("Tables created..")
