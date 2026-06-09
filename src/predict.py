import joblib
import pandas as pd
import logging
from .preprocessing import DataPreprocessor

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class RansomwarePredictor:
    """Class to handle live traffic prediction using trained models."""
    
    def __init__(self, model_path: str = 'models/Random_Forest.joblib'):
        self.model = joblib.load(model_path)
        logging.info(f"Loaded model from {model_path}")
        self.preprocessor = DataPreprocessor() # In production, load the fitted preprocessor
        
    def predict(self, df: pd.DataFrame) -> pd.DataFrame:
        """Runs the prediction pipeline on new network traffic data."""
        # Note: For production, we should apply the saved scaler. 
        # Here we assume df format corresponds to trained format.
        try:
            # Assume preprocessing is handled prior or here.
            predictions = self.model.predict(df)
            probs = self.model.predict_proba(df)[:, 1] if hasattr(self.model, 'predict_proba') else predictions
            
            results = df.copy()
            results['Prediction'] = ['Ransomware' if p == 1 else 'Benign' for p in predictions]
            results['Confidence_Score'] = probs
            return results
        except Exception as e:
            logging.error(f"Prediction failed: {e}")
            raise
