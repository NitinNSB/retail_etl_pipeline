from sqlalchemy import create_engine

def load(customers_df, products_df, sales_df, db_url):
    engine = create_engine(db_url)
    
    customers_df.to_sql("dim_customers", engine, if_exists = "append", index = False)
    products_df.to_sql("dim_products", engine, if_exists="append", index=False)
    sales_df.to_sql("fact_sales", engine, if_exists="append", index=False)
    
    print("All tables loaded successfully!")