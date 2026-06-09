import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from sklearn.metrics import (accuracy_score, precision_score, recall_score, 
                             f1_score, roc_auc_score, confusion_matrix, roc_curve)
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class ModelEvaluator:
    """Class to evaluate ML models and generate comparative metrics."""
    
    def __init__(self):
        self.results = {}

    def evaluate(self, models: dict, X_test: pd.DataFrame, y_test: pd.Series):
        """Evaluate a dictionary of models on test data."""
        for name, model in models.items():
            logging.info(f"Evaluating {name}...")
            y_pred = model.predict(X_test)
            y_prob = model.predict_proba(X_test)[:, 1] if hasattr(model, "predict_proba") else y_pred
            
            metrics = {
                'Accuracy': accuracy_score(y_test, y_pred),
                'Precision': precision_score(y_test, y_pred, zero_division=0),
                'Recall': recall_score(y_test, y_pred, zero_division=0),
                'F1 Score': f1_score(y_test, y_pred, zero_division=0),
                'ROC-AUC': roc_auc_score(y_test, y_prob)
            }
            self.results[name] = metrics
            self._plot_confusion_matrix(y_test, y_pred, name)
            
        self._plot_roc_curves(models, X_test, y_test)
        return pd.DataFrame(self.results).T

    def _plot_confusion_matrix(self, y_test, y_pred, model_name: str, out_path: str = '../results/'):
        """Generate and save confusion matrix plot."""
        if not os.path.exists(out_path):
            os.makedirs(out_path)
            
        cm = confusion_matrix(y_test, y_pred)
        plt.figure(figsize=(6, 4))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['Benign', 'Ransomware'], yticklabels=['Benign', 'Ransomware'])
        plt.title(f'{model_name} - Confusion Matrix')
        plt.ylabel('Actual Label')
        plt.xlabel('Predicted Label')
        plt.tight_layout()
        plt.savefig(os.path.join(out_path, f'{model_name}_confusion_matrix.png'))
        plt.close()

    def _plot_roc_curves(self, models, X_test, y_test, out_path: str = '../results/'):
        """Plot ROC curves for all models."""
        plt.figure(figsize=(10, 8))
        for name, model in models.items():
            if hasattr(model, "predict_proba"):
                y_prob = model.predict_proba(X_test)[:, 1]
                fpr, tpr, _ = roc_curve(y_test, y_prob)
                plt.plot(fpr, tpr, label=f'{name} (AUC = {self.results[name]["ROC-AUC"]:.3f})')
                
        plt.plot([0, 1], [0, 1], 'k--')
        plt.xlabel('False Positive Rate')
        plt.ylabel('True Positive Rate')
        plt.title('Receiver Operating Characteristic (ROC) Curve')
        plt.legend(loc='lower right')
        plt.savefig(os.path.join(out_path, 'ROC_curves_comparison.png'))
        plt.close()
