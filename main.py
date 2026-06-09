import os
import pandas as pd
import logging
from sklearn.model_selection import train_test_split

from src.preprocessing import DataPreprocessor
from src.feature_engineering import FeatureEngineer
from src.train import ModelTrainer
from src.evaluate import ModelEvaluator

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    logging.info("Starting Ransomware Detection ML Pipeline")
    
    # Paths
    dataset_path = 'dataset/CICIDS2017.csv'
    
    # 1. Load Data
    if not os.path.exists(dataset_path):
        logging.warning(f"Dataset not found at {dataset_path}. Please download CICIDS2017 and place it there.")
        logging.info("Generating dummy data for pipeline initialization & testing...")
        
        # Import our dummy data generator from app.py
        import sys
        sys.path.append(os.path.dirname(os.path.abspath(__file__)))
        from app import generate_dummy_data
        
        df = generate_dummy_data()
        df.rename(columns={'Prediction': 'Label'}, inplace=True)
        # Convert Benign/Ransomware to 0/1 for training
        df['Label'] = df['Label'].apply(lambda x: 1 if x == 'Ransomware' else 0)
    else:
        logging.info("Loading CICIDS2017 dataset...")
        df = pd.read_csv(dataset_path)

    # 2. Data Preprocessing
    logging.info("Executing Preprocessing...")
    preprocessor = DataPreprocessor()
    df_processed = preprocessor.process_pipeline(df, is_train=True)
    
    # Separate features and target
    X = df_processed.drop(columns=['Label'], errors='ignore')
    target_col = 'Label' if 'Label' in df_processed.columns else 'Label_Encoded' # adjust based on real data
    
    if target_col in df_processed.columns:
        y = df_processed[target_col]
    else:
        # Fallback for dummy
        y = pd.Series([0]*len(df))

    # 3. Feature Engineering
    logging.info("Executing Feature Engineering...")
    engineer = FeatureEngineer()
    # Select top features to reduce noise and training time
    X_selected = engineer.select_top_features(X, y, max_features=15)
    
    # 4. Train-Test Split 
    logging.info("Splitting Data...")
    X_train, X_test, y_train, y_test = train_test_split(X_selected, y, test_size=0.2, random_state=42, stratify=y)

    # 5. Train Models
    logging.info("Training Machine Learning Models...")
    trainer = ModelTrainer()
    trainer.train_all(X_train, y_train)
    trainer.save_models(path='models/')

    # 6. Evaluate Models
    logging.info("Evaluating Models...")
    evaluator = ModelEvaluator()
    results = evaluator.evaluate(trainer.trained_models, X_test, y_test)
    
    logging.info("\n--- Model Final Evaluation Metrics ---")
    logging.info("\n" + str(results))
    logging.info("Pipeline execution completed successfully. Models saved to models/ directory.")

if __name__ == "__main__":
    main()