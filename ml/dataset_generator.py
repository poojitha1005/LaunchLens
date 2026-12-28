import pandas as pd
import random

rows = []

for _ in range(1000):

    # Project evaluation factors: 1–10
    problem = random.randint(1, 10)
    innovation = random.randint(1, 10)
    feasibility = random.randint(1, 10)
    market = random.randint(1, 10)
    scalability = random.randint(1, 10)

    # Cost: 1 = Very Low, 10 = Very High
    cost = random.randint(1, 10)

    # Team experience: 1 = Beginner, 10 = Expert
    team = random.randint(1, 10)

    # Calculate synthetic project score
    score = (
        problem * 0.22 +
        innovation * 0.25 +
        feasibility * 0.20 +
        market * 0.18 +
        scalability * 0.15
    )

    # Experienced teams improve success probability
    score += team * 0.15

    # Higher cost slightly reduces success probability
    score -= cost * 0.10

    # Add small randomness
    score += random.uniform(-1.5, 1.5)

    # Success classification
    success = 1 if score >= 6.5 else 0

    rows.append([
        problem,
        innovation,
        feasibility,
        market,
        scalability,
        cost,
        team,
        success
    ])

# CREATE DATAFRAME

df = pd.DataFrame(
    rows,
    columns=[
        "ProblemImportance",
        "Innovation",
        "Feasibility",
        "Market",
        "Scalability",
        "Cost",
        "TeamExperience",
        "Success"
    ]
)


# ============================================================
# SAVE DATASET
# ============================================================

df.to_csv(
    "project_dataset.csv",
    index=False
)

print("Dataset Generated Successfully!")
print("Total Records:", len(df))
print("\nSuccess Distribution:")
print(df["Success"].value_counts())