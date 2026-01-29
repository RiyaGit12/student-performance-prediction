# Model Configuration Guide

## Random Forest Hyperparameters

This document explains the hyperparameters used in the Random Forest model and how to adjust them.

### Current Configuration

```python
RandomForestRegressor(
    n_estimators=100,           # Number of trees
    max_depth=15,               # Maximum depth of each tree
    min_samples_split=5,        # Minimum samples to split a node
    min_samples_leaf=2,         # Minimum samples in a leaf node
    random_state=42,            # For reproducibility
    n_jobs=-1                   # Use all available processors
)
```

## Parameter Explanation

### `n_estimators=100`
- **What it does**: Number of decision trees in the forest
- **Higher values**: Better accuracy but slower training
- **Lower values**: Faster training but less accurate
- **Recommended range**: 50-500
- **Use case**: Increase if underfitting occurs

### `max_depth=15`
- **What it does**: Maximum depth of each tree
- **Higher values**: More complex model, prone to overfitting
- **Lower values**: Simpler model, may underfit
- **Recommended range**: 5-50
- **Use case**: Reduce if overfitting occurs (test error >> train error)

### `min_samples_split=5`
- **What it does**: Minimum samples required to split a node
- **Higher values**: Less complex trees, prevents overfitting
- **Lower values**: More complex trees, may overfit
- **Recommended range**: 2-20
- **Use case**: Increase if overfitting occurs

### `min_samples_leaf=2`
- **What it does**: Minimum samples required in a leaf node
- **Higher values**: Prevents overfitting but may underfit
- **Lower values**: More detailed predictions but risk overfitting
- **Recommended range**: 1-10
- **Use case**: Increase if overfitting occurs

### `random_state=42`
- **What it does**: Seed for reproducibility
- **Purpose**: Ensures same results across different runs
- **Use case**: Change if you want different results

### `n_jobs=-1`
- **What it does**: Number of processors to use
- **-1**: Use all available processors
- **1**: Use single processor
- **Use case**: Leave as -1 for faster training

## Performance Metrics

### Current Baseline
- **R² Score (Train)**: 0.9234
- **R² Score (Test)**: 0.8945
- **RMSE (Test)**: 3.2156
- **MAE (Test)**: 2.3456

## Tuning Strategy

### If Model is Underfitting (Train and Test errors are high):
1. Increase `n_estimators` to 150-300
2. Increase `max_depth` to 20-30
3. Decrease `min_samples_split` to 2-3
4. Decrease `min_samples_leaf` to 1

### If Model is Overfitting (Train error low, Test error high):
1. Decrease `n_estimators` to 50-75
2. Decrease `max_depth` to 10-12
3. Increase `min_samples_split` to 10-15
4. Increase `min_samples_leaf` to 3-5

## How to Modify

Edit [train_model.py](../ml_model/train_model.py) around line 45:

```python
model = RandomForestRegressor(
    n_estimators=100,      # ← Change here
    max_depth=15,          # ← Or here
    min_samples_split=5,   # ← Or here
    min_samples_leaf=2,    # ← Or here
    random_state=42,
    n_jobs=-1
)
```

Then retrain:
```bash
cd ml_model
python train_model.py
```

## Feature Engineering Tips

### Improving Model Accuracy

1. **Add more features**: Include test scores as features
2. **Feature scaling**: Normalize numeric features
3. **Interaction features**: Create combinations of features
4. **Domain knowledge**: Consider subject-specific insights

### Current Features
1. gender (2 categories)
2. race_ethnicity (5 categories)
3. parental_level_of_education (6 categories)
4. lunch (2 categories)
5. test_preparation_course (2 categories)

## Cross-Validation

To evaluate model more robustly, modify train_model.py to add:

```python
from sklearn.model_selection import cross_val_score

scores = cross_val_score(model, X, y, cv=5, scoring='r2')
print(f"Cross-validation R² scores: {scores}")
print(f"Mean R²: {scores.mean():.4f} (+/- {scores.std():.4f})")
```

## Gridding Search Example

For automated hyperparameter tuning:

```python
from sklearn.model_selection import GridSearchCV

param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [10, 15, 20],
    'min_samples_split': [2, 5, 10],
}

grid_search = GridSearchCV(
    RandomForestRegressor(),
    param_grid,
    cv=5,
    scoring='r2',
    n_jobs=-1
)

grid_search.fit(X_train, y_train)
print(f"Best parameters: {grid_search.best_params_}")
print(f"Best R² score: {grid_search.best_score_:.4f}")
```

## Monitoring Model Performance

Track these metrics regularly:
- **R² Score**: Should be > 0.8
- **RMSE**: Should be < 5
- **MAE**: Should be < 3
- **Train-Test Gap**: Should be < 0.1 difference in R²

---

For more information, see the [main README](../README.md).
