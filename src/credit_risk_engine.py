from financial_analysis import total_transactions_per_user
import os

def calculate_credit_risk():
    """
    Calculate credit risk score for users based on total transaction amounts.
    Classifies users into deterministic risk categories: Low, Medium, High.
    
    Risk Logic:
    - Low:    amount < 50,000
    - Medium: 50,000 <= amount < 100,000
    - High:   amount >= 100,000
    
    Saves report to outputs/reports/credit_risk_report.csv
    """
    df = total_transactions_per_user()
    
    # Deterministic risk classification rules
    df['risk'] = df['amount'].apply(
        lambda x: 'Low' if x < 50000 else ('Medium' if x < 100000 else 'High')
    )
    
    # Create output directory and save report
    output_path = os.path.join("outputs", "reports")
    os.makedirs(output_path, exist_ok=True)
    report_file = os.path.join(output_path, "credit_risk_report.csv")
    df.to_csv(report_file, index=False)
    
    return df

if __name__ == "__main__":
    risk_report = calculate_credit_risk()
    print(f"Credit risk report saved.\nRows: {len(risk_report)}")
