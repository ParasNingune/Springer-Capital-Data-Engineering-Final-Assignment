import pandas as pd
import pytz
from datetime import datetime

# Define file paths
data_folder = "./dataset/"
files = {
    "lead_logs": "lead_log.csv",
    "user_referrals": "user_referrals.csv",
    "user_referral_logs": "user_referral_logs.csv",
    "user_logs": "user_logs.csv",
    "user_referral_statuses": "user_referral_statuses.csv",
    "referral_rewards": "referral_rewards.csv",
    "paid_transactions": "paid_transactions.csv",
}

# Load CSV files
def load_data(files, folder):
    data = {}
    for name, file in files.items():
        data[name] = pd.read_csv(folder + file)
    return data

# Data profiling
def data_profiling(data):
    profiling_results = {}
    for name, df in data.items():
        profiling_results[name] = {
            "null_counts": df.isnull().sum().to_dict(),
            "distinct_counts": df.nunique().to_dict(),
        }
    return profiling_results

# Data cleaning
def clean_data(data):
    cleaned_data = {}
    for name, df in data.items():
        # Handle missing values
        df.fillna("Unknown", inplace=True)
        
        # Correct data types
        for col in df.select_dtypes(include=['object']).columns:
            df[col] = df[col].str.strip()
            if col != "club_name":
                df[col] = df[col].str.title()
        
        cleaned_data[name] = df
    return cleaned_data

# Data processing
def process_data(data):
    # Example: Convert timestamps to local time
    for name, df in data.items():
        for col in df.columns:
            if "timestamp" in col.lower():
                df[col] = pd.to_datetime(df[col]).dt.tz_localize('UTC').dt.tz_convert('Asia/Jakarta')
    # Example join: user_referrals with user_logs (referrer info)
    merged = data["user_referrals"].merge(
        data["user_logs"], left_on="referrer_id", right_on="user_id", how="left", suffixes=("", "_referrer")
    )
    # Add more joins and processing as needed
    return merged

# Fraud detection logic
def apply_fraud_logic(df):
    # Placeholder for fraud detection logic
    df["is_business_logic_valid"] = True  # Dummy logic for now
    return df

# Save final report
def save_report(data, output_path):
    data.to_csv(output_path, index=False)

# Save profiling results to file
def save_profiling_results(profiling_results, output_path):
    with open(output_path, "w") as f:
        for table, results in profiling_results.items():
            f.write(f"Table: {table}\n")
            f.write(f"Null Counts: {results['null_counts']}\n")
            f.write(f"Distinct Counts: {results['distinct_counts']}\n\n")

# Main pipeline
def main():
    # Load data
    data = load_data(files, data_folder)

    # Profile data
    profiling_results = data_profiling(data)
    print("Data Profiling Results:", profiling_results)
    save_profiling_results(profiling_results, "profiling_results.txt")

    # Clean data
    data = clean_data(data)

    # Process data (returns merged DataFrame)
    processed_df = process_data(data)

    # Apply fraud detection logic (returns final DataFrame)
    final_report = apply_fraud_logic(processed_df)

    # Save final report
    save_report(final_report, "final_report.csv")

if __name__ == "__main__":
    main()
