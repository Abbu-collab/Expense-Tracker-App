from src.data_generator import generate_data
from src.data_loader import load_data
from src.data_cleaning import clean_data
from src.feature_engineering import add_features
from src.analysis import analyze_data
from src.visualization import visualize_data
from src.insights import generate_insights

def main():
    # Step 1: Generate data
    generate_data()

    # Step 2: Load data
    df = load_data()

    # Step 3: Clean data
    df = clean_data(df)

    # Step 4: Feature engineering
    df = add_features(df)

    # Step 5: Analysis
    category_spend, monthly_spend = analyze_data(df)

    # Step 6: Visualization
    visualize_data(category_spend, monthly_spend)

    # Step 7: Insights
    generate_insights(df)

    print("\nProject executed successfully!")

if __name__ == "__main__":
    main()