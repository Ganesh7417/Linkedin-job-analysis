import os
import argparse
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def main(input_csv, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    # Load dataset
    df = pd.read_csv(input_csv)

    # Clean column names (strip spaces only, keep actual names)
    df.columns = [col.strip() for col in df.columns]

    # Ensure required columns exist
    required_cols = ["Job Title", "Location"]
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing column: {col}")

    # --- Trend 1: Job Titles ---
    job_counts = df["Job Title"].value_counts().head(10)
    plt.figure(figsize=(10,6))
    sns.barplot(y=job_counts.index, x=job_counts.values)
    plt.title("Top 10 Job Titles")
    plt.xlabel("Count")
    plt.ylabel("Job Title")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "trend_job_titles.png"))
    plt.close()

    # --- Trend 2: Locations ---
    city_counts = df["Location"].value_counts().head(10)
    plt.figure(figsize=(10,6))
    sns.barplot(y=city_counts.index, x=city_counts.values)
    plt.title("Top 10 Cities with Job Postings")
    plt.xlabel("Count")
    plt.ylabel("City")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "trend_by_city.png"))
    plt.close()

    # --- Job Demand Recommendation ---
    with open(os.path.join(output_dir, "job_demand_recommendations.txt"), "w") as f:
        f.write("Job Demand Recommendations\n")
        f.write("===========================\n\n")

        f.write("Top Job Roles:\n")
        f.write(", ".join(job_counts.index) + "\n\n")

        f.write("Top Cities for Jobs:\n")
        f.write(", ".join(city_counts.index) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="LinkedIn Job Trend Analysis")
    parser.add_argument("--csv", type=str, required=False, 
                        default="C:/Users/ganesh/Downloads/linkedin_job_analysis/linkedin_job_trends.csv", 
                        help="Input CSV file path")
    parser.add_argument("--out", type=str, required=False, 
                        default="C:/Users/ganesh/Downloads/linkedin_job_analysis/outputs", 
                        help="Output directory")
    args = parser.parse_args()

    main(args.csv, args.out)

    print(f"\n✅ Analysis complete! Check your results in: {os.path.abspath(args.out)}")
