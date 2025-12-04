import mysql.connector

def load_data(df):
    conn = mysql.connector.connect(
        # host="localhost",
        host="host.docker.internal",
        port="3306",
        user="root",
        password="Root1234*",
        database="etl_project"
    )

    cursor = conn.cursor()

    query = """
    INSERT INTO btc_prices (timestamp_utc, price_usd)
    VALUES (%s, %s)
    """

    for _, row in df.iterrows():
        cursor.execute(query, (row["timestamp_utc"], row["price_usd"]))

    conn.commit()
    cursor.close()
    conn.close()

    print("Data loaded into MySQL")
