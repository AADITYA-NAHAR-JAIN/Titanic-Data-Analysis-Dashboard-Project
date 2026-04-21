import pandas as pd

def add_features(input_path, output_path):
    df = pd.read_csv(input_path)

    # -----------------------------
    # Feature Engineering
    # -----------------------------

    # Family Size
    df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

    # Age Groups
    df['AgeGroup'] = pd.cut(
        df['Age'],
        bins=[0, 12, 20, 40, 60, 100],
        labels=['Child', 'Teen', 'Adult', 'Middle', 'Senior']
    )

    # Fare per Person
    df['FarePerPerson'] = df['Fare'] / df['FamilySize']

    # Save updated dataset
    df.to_csv(output_path, index=False)
    print("✅ Feature engineering completed!")

if __name__ == "__main__":
    add_features("data/processed/cleaned_titanic.csv",
                 "data/processed/cleaned_titanic.csv")