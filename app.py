import streamlit as st

from services.research_service import get_research_resources
from services.gemini_service import validate_project
from services.scoring import calculate_score
from ml.predict import predict_success
from ui.report import generate_pdf
# PAGE CONFIGURATION
st.set_page_config(
    page_title="LaunchLens",
    page_icon="🚀",
    layout="wide"
)
# CACHED AI FUNCTIONS
@st.cache_data(show_spinner=False)
def cached_validate_project(
    project_name,
    industry,
    target_users,
    problem_statement
):
    """
    Gemini analysis is generated only once
    for the exact same project input.
    """

    return validate_project(
        project_name,
        industry,
        target_users,
        problem_statement
    )


@st.cache_data(show_spinner=False)
def cached_research(
    project_name,
    industry,
    problem_statement
):
    """
    Research recommendations are generated only once
    for the exact same project input.
    """

    return get_research_resources(
        project_name,
        industry,
        problem_statement
    )


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("🚀 LaunchLens")

    st.success("AI Project Validation Platform")

    st.markdown("---")

    st.write("### 🛠 Tech Stack")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• Gemini API")
    st.write("• Scikit-learn")
    st.write("• ReportLab")

    st.markdown("---")

    st.info(
        """
Built for students, innovators and startup founders.

Validate your idea before building it.
"""
    )


# ============================================================
# MAIN TITLE
# ============================================================

st.title("🚀 LaunchLens")
st.subheader("Validate Before You Build")

st.markdown("---")


# ============================================================
# USER INPUT
# ============================================================

project_name = st.text_input(
    "Project Name"
)

industry = st.selectbox(
    "Industry",
    [
        "Education",
        "Healthcare",
        "Finance",
        "Agriculture",
        "Artificial Intelligence",
        "Sports",
        "Entertainment",
        "E-Commerce",
        "Transportation",
        "Other"
    ]
)

target_users = st.text_input(
    "Target Users"
)

problem_statement = st.text_area(
    "Describe your project idea",
    height=200
)

st.markdown("### ⚙ Project Factors")

col1, col2, col3 = st.columns(3)

with col1:
    scalability = st.slider(
        "📈 Scalability",
        min_value=1,
        max_value=10,
        value=7
    )

with col2:
    cost = st.slider(
        "💰 Development Cost",
        min_value=1,
        max_value=10,
        value=5
    )

with col3:
    team_experience = st.slider(
        "👥 Team Experience",
        min_value=1,
        max_value=10,
        value=5
    )


# ============================================================
# VALIDATE BUTTON
# ============================================================

if st.button("🚀 Validate Idea"):

    if not project_name or not problem_statement:

        st.warning(
            "Please fill all required fields."
        )

    else:

        with st.spinner(
            "Analyzing your project..."
        ):

            # ------------------------------------------------
            # AI ANALYSIS
            # ------------------------------------------------

            result = cached_validate_project(
                project_name,
                industry,
                target_users,
                problem_statement
            )

            # ------------------------------------------------
            # LAUNCHLENS SCORE
            # ------------------------------------------------

            score = calculate_score(
                result
            )

            # ------------------------------------------------
            # RESEARCH
            # ------------------------------------------------

            research = cached_research(
                project_name,
                industry,
                problem_statement
            )

            # ------------------------------------------------
            # MACHINE LEARNING PREDICTION
            # ------------------------------------------------
        prediction, probability, feature_importance = predict_success(

             result["problem_importance"],

            result["innovation_score"],

            result["technical_feasibility"],

            result["market_potential"],

            scalability,

            cost,

            team_experience
        )
        # TABS
        tab1, tab2, tab3, tab4 = st.tabs(
            [
                "📊 Dashboard",
                "🤖 AI Analysis",
                "📚 Research",
                "📄 Report"
            ]
        )


        # ====================================================
        # TAB 1 — DASHBOARD
        # ====================================================

        with tab1:

            st.header(
                "📊 LaunchLens Evaluation"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Overall Score",
                f"{score['overall_score']}/10"
            )

            col2.metric(
                "Grade",
                score["grade"]
            )

            col3.metric(
                "Recommendation",
                score["recommendation"]
            )


            # ------------------------------------------------
            # ML PREDICTION
            # ------------------------------------------------

            st.markdown("---")

            st.header(
                "🤖 Machine Learning Prediction"
            )

            st.metric(
                "Project Success Probability",
                f"{probability}%"
            )


            if probability >= 80:

                st.success(
                    "🟢 Excellent chance of success!"
                )

            elif probability >= 60:

                st.info(
                    "🔵 Promising project with good potential."
                )

            elif probability >= 40:

                st.warning(
                    "🟡 Needs refinement before development."
                )

            else:

                st.error(
                    "🔴 High-risk project. Consider improving the idea."
                )

    # ML FEATURE IMPORTANCE

        st.markdown("---")

        st.header(
            "🔍 What Influenced the Prediction?"
        )

        st.write(
            "The Random Forest model uses these factors to "
            "evaluate the project's potential."
        )

        for _, row in feature_importance.iterrows():

         feature_name = row["Feature"]

        percentage = row["Percentage"]

    # Make feature names user-friendly

        display_names = {

            "ProblemImportance":
            "❗ Problem Importance",

            "Innovation":
                "💡 Innovation",

            "Feasibility":
                "⚙ Technical Feasibility",

            "Market":
                "📈 Market Potential",

            "Scalability":
                "🚀 Scalability",

            "Cost":
                "💰 Development Cost",

            "TeamExperience":
                "👥 Team Experience"
        }

        display_name = display_names.get(
            feature_name,
            feature_name
        )

        st.write(
            f"**{display_name} — {percentage}%**"
        )

        st.progress(
            min(percentage / 100, 1.0)
        )
            # AI SCORES
        st.markdown("---")

        st.header(
            "📈 AI Scores"
            )


        c1, c2, c3, c4 = st.columns(4)


        with c1:

                st.subheader(
                    "💡 Innovation"
                )

                st.progress(
                    result["innovation_score"] / 10
                )

                st.write(
                    f"{result['innovation_score']}/10"
                )


        with c2:

                st.subheader(
                    "⚙ Feasibility"
                )

                st.progress(
                    result["technical_feasibility"] / 10
                )

                st.write(
                    f"{result['technical_feasibility']}/10"
                )


        with c3:

                st.subheader(
                    "📈 Market"
                )

                st.progress(
                    result["market_potential"] / 10
                )

                st.write(
                    f"{result['market_potential']}/10"
                )


        with c4:

                st.subheader(
                    "❗ Problem"
                )

                st.progress(
                    result["problem_importance"] / 10
                )

                st.write(
                    f"{result['problem_importance']}/10"
                )

        # TAB 2 — AI ANALYSIS
        with tab2:

            st.header(
                "🤖 AI Project Analysis"
            )
            # PROBLEM VALIDATION
            st.subheader(
                "📝 Problem Validation"
            )

            st.write(
                result["problem_validation"]
            )
            # TARGET USERS
            st.subheader(
                "👥 Target Users"
            )

            st.write(
                result["target_users"]
            )
            # COMPETITORS
            st.subheader(
                "🏢 Competitors"
            )

            st.write(
                result["competitors"]
            )


            st.markdown("---")

            # SWOT
            st.header(
                "📊 SWOT Analysis"
            )


            st.subheader(
                "✅ Strengths"
            )

            st.write(
                result["strengths"]
            )


            st.subheader(
                "❌ Weaknesses"
            )

            st.write(
                result["weaknesses"]
            )


            st.subheader(
                "📈 Opportunities"
            )

            st.write(
                result["opportunities"]
            )


            st.subheader(
                "⚠ Threats"
            )

            st.write(
                result["threats"]
            )


            st.markdown("---")
            # MVP FEATURES
            st.header(
                "🚀 Suggested MVP Features"
            )

            for feature in result["mvp_features"]:

                st.write(
                    "✅",
                    feature
                )


            st.markdown("---")

            # RISKS
            st.header(
                "⚠ Risks"
            )

            st.write(
                result["risks"]
            )


            st.markdown("---")

            # FUTURE SCOPE

            st.header(
                "🌍 Future Scope"
            )

            st.write(
                result["future_scope"]
            )

        # TAB 3 — RESEARCH

        with tab3:

            st.header(
                "📚 Research Assistant"
            )

            # RESEARCH PAPERS

            st.subheader(
                "📖 Suggested Research Papers"
            )

            for paper in research["research_papers"]:

                with st.expander(
                    paper["title"]
                ):

                    st.write(
                        paper["summary"]
                    )

            # GITHUB PROJECTS

            st.subheader(
                "💻 Similar GitHub Projects"
            )

            for repo in research["github_projects"]:

                with st.expander(
                    repo["name"]
                ):

                    st.write(
                        repo["description"]
                    )

            # DATASETS

            st.subheader(
                "📦 Recommended Datasets"
            )

            for dataset in research["datasets"]:

                with st.expander(
                    dataset["name"]
                ):

                    st.write(
                        dataset["description"]
                    )

            # TECH STACK

            st.subheader(
                "🛠 Recommended Tech Stack"
            )

            stack = research["tech_stack"]

            col1, col2 = st.columns(2)

            with col1:

                st.markdown(
                    "### 💻 Frontend"
                )

                st.write(
                    stack["frontend"]
                )

                st.markdown(
                    "### ⚙ Backend"
                )

                st.write(
                    stack["backend"]
                )

                st.markdown(
                    "### 🗄 Database"
                )

                st.write(
                    stack["database"]
                )

            with col2:

                st.markdown(
                    "### 🤖 AI Framework"
                )

                st.write(
                    stack["ai_framework"]
                )

                st.markdown(
                    "### ☁ Deployment"
                )

                st.write(
                    stack["deployment"]
                )
            # ROADMAP
            st.subheader(
                "🗺 Development Roadmap"
            )

            for i, step in enumerate(
                research["roadmap"],
                start=1
            ):

                st.write(
                    f"**Week {i}:** {step}"
                )

        # TAB 4 — REPORT

        with tab4:

            st.header(
                "📄 Download Report"
            )

            pdf = generate_pdf(
                project_name,
                score,
                probability,
                result
            )


            st.download_button(

                label="📥 Download LaunchLens Report",

                data=pdf,

                file_name=(
                    f"{project_name}_LaunchLens_Report.pdf"
                ),

                mime="application/pdf"
            )

        # PROJECT SUMMARY

        st.markdown("---")

        st.success(
            "🎉 Project analysis completed successfully!"
        )

        st.info(
            f"""
### 📌 Project Summary

**Project:** {project_name}

**Industry:** {industry}

**Target Users:** {target_users}
"""
        )