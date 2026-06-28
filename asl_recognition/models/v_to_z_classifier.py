import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import pickle
import os

class ASLVtoZClassifier:
    """
    A specialized classifier for American Sign Language letters V to Z based on hand landmarks.
    """
    
    def __init__(self, model_type='random_forest'):
        self.model_type = model_type
        if model_type == 'random_forest':
            self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        else:
            raise ValueError(f"Unsupported model type: {model_type}")
        self.label_mapping = None
        self.reverse_mapping = None
        self.letters = ['V', 'W', 'X', 'Y', 'Z']

    def train(self, X, y, label_mapping=None, tune_hyperparams=False):
        if label_mapping:
            v_to_z_indices = []
            v_to_z_mapping = {}
            new_idx = 0
            for letter in self.letters:
                if letter in label_mapping.values():
                    for idx, label in label_mapping.items():
                        if label == letter:
                            v_to_z_indices.append(idx)
                            v_to_z_mapping[idx] = new_idx
                            new_idx += 1
            mask = np.isin(y, v_to_z_indices)
            X = X[mask]
            new_y = np.array([v_to_z_mapping[label] for label in y[mask]])
            y = new_y
            self.label_mapping = {i: self.letters[i] for i in range(len(self.letters))}
        X_train, X_val, y_train, y_val = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y)
        if not self.label_mapping:
            self.label_mapping = label_mapping
        if self.label_mapping:
            self.reverse_mapping = {v: k for k, v in self.label_mapping.items()}
        if tune_hyperparams and self.model_type == 'random_forest':
            param_grid = {
                'n_estimators': [50, 100, 200],
                'max_depth': [None, 10, 20, 30],
                'min_samples_split': [2, 5, 10]
            }
            grid_search = GridSearchCV(
                self.model, param_grid, cv=5, scoring='accuracy', n_jobs=-1)
            grid_search.fit(X_train, y_train)
            print(f"Best parameters: {grid_search.best_params_}")
            self.model = grid_search.best_estimator_
        else:
            self.model.fit(X_train, y_train)
        val_accuracy = self.model.score(X_val, y_val)
        print(f"Validation accuracy: {val_accuracy:.4f}")
        y_pred = self.model.predict(X_val)
        print("\nClassification Report:")
        print(classification_report(y_val, y_pred))
        return self.model

    def evaluate(self, X, y):
        if self.model is None:
            raise ValueError("Model has not been trained yet.")
        y_pred = self.model.predict(X)
        accuracy = (y_pred == y).mean()
        print(f"Test accuracy: {accuracy:.4f}")
        print("\nClassification Report:")
        print(classification_report(y, y_pred))
        self.plot_confusion_matrix(y, y_pred)
        return accuracy

    def predict(self, landmarks):
        try:
            if self.model is None:
                raise ValueError("Model has not been trained yet.")
            if landmarks.ndim == 1:
                landmarks = landmarks.reshape(1, -1)
            print(f"Landmarks shape for prediction: {landmarks.shape}")
            label_idx = self.model.predict(landmarks)[0]
            print(f"Predicted label_idx: {label_idx}")
            proba = self.model.predict_proba(landmarks)[0]
            confidence = proba[label_idx]
            if self.reverse_mapping:
                if label_idx in self.reverse_mapping:
                    label = self.reverse_mapping[label_idx]
                else:
                    label = str(label_idx)
                    print(f"Warning: label_idx {label_idx} not found in mapping, using as is")
            else:
                label = str(label_idx)
            print(f"Final predicted label: {label} with confidence {confidence}")
            return label, confidence
        except Exception as e:
            print(f"Error in predict method: {str(e)}")
            import traceback
            traceback.print_exc()
            return "error", 0.0

    def save(self, model_path):
        if self.model is None:
            raise ValueError("Model has not been trained yet.")
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        with open(model_path, 'wb') as f:
            pickle.dump({
                'model': self.model,
                'label_mapping': self.label_mapping
            }, f)
        print(f"Model saved to {model_path}")

    def load(self, model_path):
        try:
            with open(model_path, 'rb') as f:
                data = pickle.load(f)
            if isinstance(data, dict):
                if 'model' in data:
                    self.model = data['model']
                if 'label_mapping' in data:
                    self.label_mapping = data['label_mapping']
            else:
                self.model = data
            if self.label_mapping:
                self.reverse_mapping = {v: k for k, v in self.label_mapping.items()}
            print(f"Model loaded from {model_path}")
            if hasattr(self.model, 'n_estimators'):
                print(f"Random Forest model with {self.model.n_estimators} trees")
            if self.label_mapping:
                print(f"Label mapping: {self.label_mapping}")
        except Exception as e:
            print(f"Error loading model: {str(e)}")
            import traceback
            traceback.print_exc()

    def plot_confusion_matrix(self, y_true, y_pred):
        cm = confusion_matrix(y_true, y_pred)
        plt.figure(figsize=(10, 8))
        plt.imshow(cm, interpolation='nearest', cmap=plt.cm.Blues)
        plt.title("Confusion Matrix")
        plt.colorbar()
        if self.reverse_mapping:
            classes = [self.reverse_mapping[i] for i in sorted(self.reverse_mapping.keys())]
            tick_marks = np.arange(len(classes))
            plt.xticks(tick_marks, classes, rotation=90)
            plt.yticks(tick_marks, classes)
        thresh = cm.max() / 2.
        for i in range(cm.shape[0]):
            for j in range(cm.shape[1]):
                plt.text(j, i, format(cm[i, j], 'd'),
                         horizontalalignment="center",
                         color="white" if cm[i, j] > thresh else "black")
        plt.tight_layout()
        plt.ylabel('True label')
        plt.xlabel('Predicted label')
        plt.show()

    def feature_importance(self):
        if self.model_type != 'random_forest':
            raise ValueError("Feature importance is only available for tree-based models.")
        return self.model.feature_importances_ 