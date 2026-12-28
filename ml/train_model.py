import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


# ============================================================
# FILE PATHS
# ============================================================

current_dir = os.path.dirname(os.path.abspath(__file__))

dataset_path = os.path.join(
    current_dir,
    "project_dataset.csv"
)

model_path = os.path.join(
    current_dir,
    "model.pkl"
)


# ============================================================
# LOAD DATASET
# ============================================================

print("\n========================================")
print("       LaunchLens ML Training")
print("========================================\n")

print("Loading dataset...")

df = pd.read_csv(dataset_path)

print(f"Dataset loaded successfully!")
print(f"Number of records: {len(df)}")
print(f"Number of features: {len(df.columns) - 1}")


# ============================================================
# DISPLAY DATASET INFORMATION
# ============================================================

print("\nDataset columns:")
print(df.columns.tolist())

print("\nSuccess distribution:")
print(df["Success"].value_counts())


# ============================================================
# FEATURES AND TARGET
# ============================================================

X = df.drop(
    "Success",
    axis=1
)

y = df["Success"]

# TRAIN / TEST SPLIT


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))

# RANDOM FOREST MODEL

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"
)


print("\nTraining Random Forest model...")

model.fit(
    X_train,
    y_train
)

print("Model training completed!")

# PREDICTIONS

predictions = model.predict(
    X_test
)

# MODEL EVALUATION

accuracy = accuracy_score(
    y_test,
    predictions
)

precision = precision_score(
    y_test,
    predictions,
    zero_division=0
)

recall = recall_score(
    y_test,
    predictions,
    zero_division=0
)

f1 = f1_score(
    y_test,
    predictions,
    zero_division=0
)

# DISPLAY METRICS

print("\n========================================")
print("           MODEL PERFORMANCE")
print("========================================")

print(
    f"\nAccuracy  : {accuracy * 100:.2f}%"
)

print(
    f"Precision : {precision * 100:.2f}%"
)

print(
    f"Recall    : {recall * 100:.2f}%"
)

print(
    f"F1-Score  : {f1 * 100:.2f}%"
)

# CONFUSION MATRIX

cm = confusion_matrix(
    y_test,
    predictions
)

print("\n========================================")
print("          CONFUSION MATRIX")
print("========================================")

print(cm)

# CLASSIFICATION REPORT

print("\n========================================")
print("       CLASSIFICATION REPORT")
print("========================================")

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)

# FEATURE IMPORTANCE

print("\n========================================")
print("         FEATURE IMPORTANCE")
print("========================================")

feature_importance = pd.DataFrame({

    "Feature": X.columns,

    "Importance": model.feature_importances_

})

feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

print(
    feature_importance.to_string(
        index=False
    )
)
# SAVE MODEL

joblib.dump(
    model,
    model_path
)

print("\n========================================")
print("Model saved successfully!")
print("Location:")
print(model_path)
print("========================================\n")