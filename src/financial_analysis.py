from data_ingestion import fetch_table
import os

def total_transactions_per_user():
    """
    Merge users, accounts, transactions and calculate total amount per user.
    Joins users → bank_accounts → transactions and aggregates total amount per user.
    Returns DataFrame and saves to outputs/reports/total_transactions_per_user.csv
    """
    users = fetch_table("users")
    accounts = fetch_table("bank_accounts")
    transactions = fetch_table("transactions")
    
    # Join accounts with transactions
    df = transactions.merge(accounts, on='account_id')
    # Aggregate total amount per user
    df_sum = df.groupby('user_id')['amount'].sum().reset_index()
    # Join with user information
    result = df_sum.merge(users, on='user_id')
    
    # Save to CSV
    output_path = os.path.join("outputs", "reports")
    os.makedirs(output_path, exist_ok=True)
    report_file = os.path.join(output_path, "total_transactions_per_user.csv")
    result.to_csv(report_file, index=False)
    
    return result


if __name__ == "__main__":
    report = total_transactions_per_user()
    print(f"Total transactions per user report saved.\nRows: {len(report)}")
