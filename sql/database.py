from sqlalchemy import create_engine, text

def create_database(user, password, host, port, db):


    # create a engine
    engine = create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}")

    # connecting to db
    with engine.connect() as conn:
        conn = conn.execution_options(isolation_level="AUTOCOMMIT")
        try:
            conn.execute(text(f"CREATE DATABASE {db}"))
            print(f"Database '{db}' created successfully!")
        except Exception as e:
            print("Error creating database:", e)

