import os
import joblib
import pandas as pd

# LOAD TRAINED MODEL

current_dir = os.path.dirname(
    os.path.abspath(__file__)
)

model_path = os.path.join(
    current_dir,
    "model.pkl"
)

model = joblib.load(model_path)

# PREDICT PROJECT SUCCESS

def predict_success(
    problem,
    innovation,
    feasibility,
    market,
    scalability,
    cost,
    team
):

    data = pd.DataFrame([{

        "ProblemImportance": problem,

        "Innovation": innovation,

        "Feasibility": feasibility,

        "Market": market,

        "Scalability": scalability,

        "Cost": cost,

        "TeamExperience": team

    }])


    # --------------------------------------------------------
    # Prediction
    # --------------------------------------------------------

    prediction = model.predict(data)[0]


    # --------------------------------------------------------
    # Probability
    # --------------------------------------------------------

    probabilities = model.predict_proba(data)[0]

    class_index = list(
        model.classes_
    ).index(1)

    probability = probabilities[class_index]
    
    # Feature Importance


    feature_importance = pd.DataFrame({

        "Feature": data.columns,

        "Importance": model.feature_importances_

    })


    feature_importance = feature_importance.sort_values(

        by="Importance",

        ascending=False

    )


    # Convert to percentage

    feature_importance["Percentage"] = (

        feature_importance["Importance"] * 100

    ).round(2)


    return (
        prediction,
        round(probability * 100, 2),
        feature_importance
    )