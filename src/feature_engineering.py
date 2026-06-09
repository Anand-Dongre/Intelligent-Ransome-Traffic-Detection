import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import SelectFromModel
from sklearn.decomposition import PCA
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class FeatureEngineer:
    """Class to handle feature selection and dimensionality reduction."""
    
    def __init__(self):
        self.pca = PCA(n_components=0.95) # Retain 95% of variance
        self.selector = None
        self.selected_features = None

    def select_top_features(self, X: pd.DataFrame, y: pd.Series, max_features: int = 20) -> pd.DataFrame:
        """Select top features based on Tree-based feature importance."""
        logging.info("Selecting top features...")
        rf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
        self.selector = SelectFromModel(rf, max_features=max_features, prefit=False)
        self.selector.fit(X, y)
        
        selected_mask = self.selector.get_support()
        self.selected_features = X.columns[selected_mask]
        
        logging.info(f"Selected {len(self.selected_features)} features.")
        return X[self.selected_features]

    def apply_dimensionality_reduction(self, X: pd.DataFrame, fit: bool = True) -> pd.DataFrame:
        """Apply PCA for dimensionality reduction."""
        logging.info("Applying PCA...")
        if fit:
            components = self.pca.fit_transform(X)
        else:
            components = self.pca.transform(X)
        
        col_names = [f"PC_{i+1}" for i in range(components.shape[1])]
        return pd.DataFrame(components, columns=col_names, index=X.index)

    def extract_statistical_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Extract higher-order statistical features (interactions)."""
        logging.info("Extracting statistical interactions...")
        # For demonstration purposes, creating some interaction terms
        numeric_cols = df.select_dtypes(include=[np.number]).columns[:5] # Top 5 to avoid explosion
        
        for i in range(len(numeric_cols)):
            for j in range(i+1, len(numeric_cols)):
                col1, col2 = numeric_cols[i], numeric_cols[j]
                df[f'{col1}_x_{col2}'] = df[col1] * df[col2]
        return df
