from src.data_cleaning import clean_data
from src.feature_engineering import add_features
from src.visualization import create_plots

RAW_PATH = "data/raw/titanic.csv"
CLEAN_PATH = "data/processed/cleaned_titanic.csv"

# Step 1: Clean data
clean_data(RAW_PATH, CLEAN_PATH)

# Step 2: Feature engineering
add_features(CLEAN_PATH, CLEAN_PATH)

# Step 3: Visualization
create_plots(CLEAN_PATH)

print("🚀 Full pipeline executed successfully!")