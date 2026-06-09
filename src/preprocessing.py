import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.impute import SimpleImputer
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class DataPreprocessor:
    """Class to handle data preprocessing for CICIDS2017 dataset."""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.imputer = SimpleImputer(strategy='median')
        self.feature_columns = None
        
    def handle_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        """Imput missing values using median strategy."""
        logging.info("Handling missing values...")
        df.replace([np.inf, -np.inf], np.nan, inplace=True)
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        df[numeric_cols] = self.imputer.fit_transform(df[numeric_cols])
        return df

    def remove_outliers(self, df: pd.DataFrame, columns: list) -> pd.DataFrame:
        """Remove outliers using IQR method for specific columns."""
        logging.info("Removing outliers...")
        for col in columns:
            if col in df.columns:
                Q1 = df[col].quantile(0.25)
                Q3 = df[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
        return df

    def encode_labels(self, df: pd.DataFrame, label_col: str = 'Label') -> pd.DataFrame:
        """Encode target labels (Benign: 0, Ransomware/Malicious: 1)."""
        logging.info("Encoding labels...")
        if label_col in df.columns:
            # Simplification: Treat 'BENIGN' as 0 and everything else as 1 (Ransomware)
            df[label_col] = df[label_col].apply(lambda x: 0 if x == 'BENIGN' else 1)
        return df

    def scale_features(self, df: pd.DataFrame, target_col: str = 'Label', fit: bool = True) -> pd.DataFrame:
        """Scale numerical features using StandardScaler."""
        logging.info("Scaling features...")
        features = df.drop(columns=[target_col], errors='ignore')
        if fit:
            self.feature_columns = features.columns
            scaled_features = self.scaler.fit_transform(features)
        else:
            if self.feature_columns is not None:
                features = features[self.feature_columns]
            scaled_features = self.scaler.transform(features)
            
        scaled_df = pd.DataFrame(scaled_features, columns=features.columns, index=df.index)
        if target_col in df.columns:
            scaled_df[target_col] = df[target_col]
        return scaled_df

    def process_pipeline(self, df: pd.DataFrame, is_train: bool = True) -> pd.DataFrame:
        """Execute the full preprocessing pipeline."""
        df_processed = df.copy()
        df_processed = self.handle_missing_values(df_processed)
        df_processed = self.encode_labels(df_processed)
        df_processed = self.scale_features(df_processed, fit=is_train)
        return df_processed
