"""
Student Performance Prediction Model
This script loads the dataset, preprocesses it, and trains a Random Forest model.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import joblib
import os

# Set the path to the dataset
DATASET_PATH = os.path.join(os.path.dirname(__file__), '..', 'dataset', 'StudentsPerformance.csv')
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'student_performance_model.pkl')
ENCODER_PATH = os.path.join(os.path.dirname(__file__), 'label_encoders.pkl')

def load_data(filepath):
    """Load the dataset from CSV file."""
    print(f"Loading data from {filepath}...")
    data = pd.read_csv(filepath)
    print(f"Dataset shape: {data.shape}")
    print(f"Columns: {list(data.columns)}")
    return data

def preprocess_data(data):
    """Preprocess the data and encode categorical variables."""
    print("\nPreprocessing data...")
    
    # Create a copy to avoid modifying the original data
    df = data.copy()
    
    # Separate features and target
    X = df.drop(['math_score', 'reading_score', 'writing_score'], axis=1)
    y = df['math_score']  # Predicting math score
    
    # Store label encoders for later use
    label_encoders = {}
    
    # Encode categorical variables
    categorical_columns = X.select_dtypes(include='object').columns
    for col in categorical_columns:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col])
        label_encoders[col] = le
        print(f"Encoded {col}: {dict(zip(le.classes_, le.transform(le.classes_)))}")
    
    print(f"\nFeatures shape: {X.shape}")
    print(f"Target shape: {y.shape}")
    
    return X, y, label_encoders

def train_model(X, y):
    """Train a Random Forest model."""
    print("\nTraining Random Forest model...")
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    print(f"Training set size: {X_train.shape[0]}")
    print(f"Test set size: {X_test.shape[0]}")
    
    # Train the model
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=15,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    
    # Evaluate the model
    train_predictions = model.predict(X_train)
    test_predictions = model.predict(X_test)
    
    train_r2 = r2_score(y_train, train_predictions)
    test_r2 = r2_score(y_test, test_predictions)
    train_rmse = np.sqrt(mean_squared_error(y_train, train_predictions))
    test_rmse = np.sqrt(mean_squared_error(y_test, test_predictions))
    train_mae = mean_absolute_error(y_train, train_predictions)
    test_mae = mean_absolute_error(y_test, test_predictions)
    
    print("\nModel Performance:")
    print(f"Train R² Score: {train_r2:.4f}")
    print(f"Test R² Score: {test_r2:.4f}")
    print(f"Train RMSE: {train_rmse:.4f}")
    print(f"Test RMSE: {test_rmse:.4f}")
    print(f"Train MAE: {train_mae:.4f}")
    print(f"Test MAE: {test_mae:.4f}")
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'feature': X.columns,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print("\nFeature Importance:")
    print(feature_importance.to_string())
    
    return model, feature_importance

def save_model(model, label_encoders):
    """Save the trained model and encoders."""
    print(f"\nSaving model to {MODEL_PATH}...")
    joblib.dump(model, MODEL_PATH)
    
    print(f"Saving label encoders to {ENCODER_PATH}...")
    joblib.dump(label_encoders, ENCODER_PATH)
    
    print("Model and encoders saved successfully!")

def main():
    """Main function to orchestrate the pipeline."""
    print("=" * 50)
    print("Student Performance Prediction Model Training")
    print("=" * 50)
    
    # Load data
    data = load_data(DATASET_PATH)
    
    # Preprocess data
    X, y, label_encoders = preprocess_data(data)
    
    # Train model
    model, feature_importance = train_model(X, y)
    
    # Save model
    save_model(model, label_encoders)
    
    print("\n" + "=" * 50)
    print("Training completed successfully!")
    print("=" * 50)

if __name__ == "__main__":
    main()
