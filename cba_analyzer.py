import pandas as pd

def run_cba():
    df = pd.read_csv('workplace_comparison_data.csv')
    
    # Group by Scenario to see the Yearly Totals
    summary = df.groupby('Scenario').agg({
        'Total_Cost': 'sum',
        'Revenue_Generated': 'sum',
        'Net_Profit': 'sum'
    }).reset_index()
    
    # ROI Calculation (Return on Investment)
    summary['ROI_%'] = (summary['Net_Profit'] / summary['Total_Cost']) * 100
    
    # Marginal Benefit: Profit per Dollar Spent
    summary['Profit_Per_Dollar_Spent'] = summary['Net_Profit'] / summary['Total_Cost']
    
    print("\n" + "="*60)
    print("           COST-BENEFIT ANALYSIS SUMMARY (YEARLY)")
    print("="*60)
    print(summary.to_string(index=False))
    print("="*60)
    
    # Identify the Winner
    winner = summary.loc[summary['Net_Profit'].idxmax(), 'Scenario']
    print(f"\n💡 Recommendation: The {winner} scenario yields the highest Net Profit.")
    
    summary.to_csv('final_cba_report.csv', index=False)

if __name__ == "__main__":
    run_cba()