def calculate_score(result):

    innovation = result["innovation_score"]

    feasibility = result["technical_feasibility"]

    market = result["market_potential"]

    importance = result["problem_importance"]

    overall = (
        innovation * 0.30 +
        feasibility * 0.25 +
        market * 0.25 +
        importance * 0.20
    )

    overall = round(overall, 2)

    if overall >= 8.5:
        grade = "A"

        recommendation = "Highly Recommended"

    elif overall >= 7:

        grade = "B"

        recommendation = "Good Project"

    elif overall >= 5:

        grade = "C"

        recommendation = "Needs Improvement"

    else:

        grade = "D"

        recommendation = "Reconsider Idea"

    return {

        "overall_score": overall,

        "grade": grade,

        "recommendation": recommendation

    }