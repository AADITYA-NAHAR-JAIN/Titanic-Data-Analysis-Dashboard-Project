import pandas as pd

def clean_data(input_path, output_path):
    df = pd.read_csv(input_path)

    # -----------------------------
    # Handle Missing Values
    # -----------------------------
    df['Age'].fillna(df['Age'].median(), inplace=True)
    df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)

    # Drop Cabin column (too many missing)
    if 'Cabin' in df.columns:
        df.drop(columns=['Cabin'], inplace=True)

    # -----------------------------
    # Remove Duplicates
    # -----------------------------
    df.drop_duplicates(inplace=True)

    # -----------------------------
    # Fix Data Types
    # -----------------------------
    df['Survived'] = df['Survived'].astype('category')
    df['Pclass'] = df['Pclass'].astype('category')

    # Save cleaned data
    df.to_csv(output_path, index=False)
    print("✅ Data cleaning completed!")

if __name__ == "__main__":
    clean_data("data/raw/titanic.csv", "data/processed/cleaned_titanic.csv")