import os
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class ModelTrainer:
    """Class to train multiple ML models for Ransomware detection."""
    
    def __init__(self):
        self.models = {
            'Decision_Tree': DecisionTreeClassifier(random_state=42),
            'Random_Forest': RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1),
            'XGBoost': XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42),
            # SVM is computationally expensive on large datasets, using class_weight balanced
            'SVM': SVC(kernel='linear', probability=True, random_state=42, max_iter=1000)
        }
        self.trained_models = {}

    def train_all(self, X_train: pd.DataFrame, y_train: pd.Series):
        """Train all defined models."""
        for name, model in self.models.items():
            logging.info(f"Training {name}...")
            model.fit(X_train, y_train)
            self.trained_models[name] = model
            logging.info(f"{name} training complete.")

    def save_models(self, path: str = '../models/'):
        """Save trained models to disk."""
        if not os.path.exists(path):
            os.makedirs(path)
            
        for name, model in self.trained_models.items():
            model_path = os.path.join(path, f"{name}.joblib")
            joblib.dump(model, model_path)
            logging.info(f"Saved {name} to {model_path}")
