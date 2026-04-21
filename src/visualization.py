import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def create_plots(input_path):
    df = pd.read_csv(input_path)

    # Create output folder if not exists
    os.makedirs("outputs/plots", exist_ok=True)

    # -----------------------------
    # Survival Count
    # -----------------------------
    plt.figure()
    sns.countplot(x='Survived', data=df)
    plt.title("Survival Count")
    plt.savefig("outputs/plots/survival_count.png")
    plt.close()

    # -----------------------------
    # Survival by Gender
    # -----------------------------
    plt.figure()
    sns.countplot(x='Sex', hue='Survived', data=df)
    plt.title("Survival by Gender")
    plt.savefig("outputs/plots/survival_by_gender.png")
    plt.close()

    # -----------------------------
    # Age Distribution
    # -----------------------------
    plt.figure()
    sns.histplot(df['Age'], bins=30)
    plt.title("Age Distribution")
    plt.savefig("outputs/plots/age_distribution.png")
    plt.close()

    print("✅ Visualizations saved!")

if __name__ == "__main__":
    create_plots("data/processed/cleaned_titanic.csv")