from db_connection import get_connection
import pandas as pd

def fetch_table(table_name):
    """
    Fetch entire table from Oracle as Pandas DataFrame.
    Converts column names to lowercase for pandas compatibility.
    """
    conn = get_connection()
    try:
        df = pd.read_sql(f"SELECT * FROM {table_name}", con=conn)
        df.columns = df.columns.str.lower()
        return df
    finally:
        conn.close()

if __name__ == "__main__":
    users = fetch_table("users")
    accounts = fetch_table("bank_accounts")
    transactions = fetch_table("transactions")
    
    print("Users:\n", users.head())
    print("Accounts:\n", accounts.head())
    print("Transactions:\n", transactions.head())
