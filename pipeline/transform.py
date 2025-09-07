import pandas as pd

def transform(df):
    """
    Transform raw Online Retail data into 3 clean tables:
    - dim_customers
    - dim_products
    - fact_sales

    Args:
        df (pd.DataFrame): Raw data from extract()

    Returns:
        tuple: (customers_df, products_df, sales_df)

    """
    df = df.rename(columns = {"Customer ID": "CustomerID", "Price": "UnitPrice"})
    
    # Remove rows with missing values of stockcode, invoice, customerid
    df = df.dropna(subset = ['CustomerID', 'Invoice', 'StockCode'])

    # Standardize datatypes
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['CustomerID'] = df['CustomerID'].astype(int)

    # Handling missing values in other columns
    df['Description'] = df['Description'].fillna(value = "No Information")
    df['Quantity'] = df['Quantity'].fillna(value = df['Quantity'].mean())
    df['UnitPrice'] = df['UnitPrice'].fillna(value = df['UnitPrice'].mean())
    df['Country'] = df['Country'].fillna(value = df['Country'].mode()[0])
    df['InvoiceDate'] = df['InvoiceDate'].ffill()

    # -------------------
    # 1. dim_customers
    # -------------------

    customers = df[['CustomerID', 'Country']].copy()
    customers = customers.drop_duplicates(subset = 'CustomerID')
    customers = customers.rename(columns = {"CustomerID": "customer_id", "Country": "location"})
    
    # -------------------
    # 3. dim_products
    # -------------------

    products = df[['StockCode', 'Description', 'UnitPrice']].copy()
    products = products.rename(columns = {"StockCode": "product_id", "Description": "product_name", "UnitPrice": "sale_price"})
    products["cost_price"] = products["sale_price"] * 0.7  # Simulated cost price
    products = products[["product_id", "product_name", "cost_price", "sale_price"]]
    products = products.drop_duplicates(subset = 'product_id')

    # -------------------
    # 4. fact_sales
    # -------------------

    sales = df[["Invoice", "CustomerID", "StockCode", "InvoiceDate", "Quantity", "UnitPrice"]].copy()
    sales = sales.rename(columns={
        "Invoice": "transaction_id",
        "CustomerID": "customer_id",
        "StockCode": "product_id",
        "InvoiceDate": "sale_date",
        "Quantity": "quantity"
    })
    sales['UnitPrice'] = sales["quantity"] * sales["UnitPrice"]
    sales = sales.rename(columns = {"UnitPrice" : "total_sale"})
    sales = sales.drop_duplicates(subset = ['transaction_id', 'customer_id', 'product_id'])

    return customers, products, sales





