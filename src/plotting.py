import matplotlib.pyplot as plt
from credit_risk_engine import calculate_credit_risk
import os

def plot_risk_distribution():
    """
    Generate and save risk distribution visualization.
    Creates a bar chart showing count of users in each risk category.
    Saves to outputs/plots/credit_risk_distribution.png
    """
    df = calculate_credit_risk()
    counts = df['risk'].value_counts()
    
    # Create bar chart with color-coded risk levels
    plt.figure(figsize=(8, 5))
    risk_order = ['Low', 'Medium', 'High']
    colors = ['green', 'orange', 'red']
    counts_ordered = counts.reindex(risk_order, fill_value=0)
    counts_ordered.plot(kind='bar', color=colors, edgecolor='black', alpha=0.8)
    
    plt.title("Credit Risk Distribution", fontsize=14, fontweight='bold')
    plt.ylabel("Number of Users", fontsize=12)
    plt.xlabel("Risk Level", fontsize=12)
    plt.xticks(rotation=0)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    # Save plot
    output_path = os.path.join("outputs", "plots")
    os.makedirs(output_path, exist_ok=True)
    plot_file = os.path.join(output_path, "credit_risk_distribution.png")
    plt.savefig(plot_file, dpi=300, bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    plot_risk_distribution()
    print("Risk distribution plot saved to outputs/plots/credit_risk_distribution.png")
