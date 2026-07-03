import streamlit as st
import requests

import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000"


def dashboard_tab():

    st.markdown("""
# 🏠 Dashboard

Welcome back! Here's a quick overview of your expenses.
""")

    response = requests.get(f"{API_URL}/dashboard")

    if response.status_code != 200:
        st.error("Unable to load dashboard.")
        return

    dashboard = response.json()

    current_month = pd.Timestamp.today().strftime("%Y-%m")

    budget_response = requests.get(
        f"{API_URL}/budget/{current_month}"
    )

    if budget_response.status_code == 200:
        budget = budget_response.json()["amount"]
    else:
        budget = 0

    summary = dashboard["summary"]

    total_expense = summary["total_expense"]
    today_expense = summary["today_expense"]
    category_count = summary["category_count"]
    top_category = summary["top_category"]

    remaining = budget - total_expense

    if budget > 0:
        progress = total_expense / budget
    else:
        progress = 0

    st.write("")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "💰 Total Expense",
            f"₹{total_expense:,.0f}"
        )

    with col2:
        st.metric(
            "📅 Today's Expense",
            f"₹{today_expense:,.0f}"
        )

    with col3:
        st.metric(
            "🏆 Top Category",
            top_category
        )

    with col4:
        st.metric(
            "📂 Categories",
            category_count
        )

    st.divider()

    st.subheader("💵 Monthly Budget")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Budget",
        f"₹{budget:,.0f}"
    )

    col2.metric(
        "Spent",
        f"₹{total_expense:,.0f}"
    )

    col3.metric(
        "Remaining",
        f"₹{remaining:,.0f}"
    )

    st.progress(
        min(progress, 1.0)
    )

    if progress >= 1:
        st.error("⚠ Monthly budget exceeded!")

    elif progress >= 0.8:
        st.warning("⚠ You have used more than 80% of your budget.")

    else:
        st.success("✅ Budget is under control.")


    with st.expander("✏ Update Monthly Budget"):

        new_budget = st.number_input(
            "Monthly Budget",
            min_value=0,
            value=int(budget),
            step=500
        )

        if st.button("Save Budget"):

            response = requests.post(
                f"{API_URL}/budget",
                json={
                    "month": current_month,
                    "amount": new_budget
                }
            )

            if response.status_code == 200:
                st.success("Budget updated successfully.")
                st.rerun()

            else:
                st.error("Unable to update budget.")


    left, right = st.columns(2)

    df = pd.DataFrame(dashboard["category_distribution"])

    with left:

        fig = px.pie(
            df,
            names="category",
            values="total",
            hole=0.45,
            title="Category Distribution"
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        fig.update_layout(
            template="plotly_dark",
            height=340,
            margin=dict(l=20, r=20, t=50, b=20)
        )

        legend=dict(
            orientation="h",
            y=-0.15
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        trend_df = pd.DataFrame(
            dashboard["monthly_trend"]
        )

        fig = px.area(
            trend_df,
            x="month",
            y="total",
            markers=True,
            title="Monthly Expense Trend"
        )

        fig.update_layout(
            template="plotly_dark",
            height=340,
            margin=dict(l=20, r=20, t=50, b=20),
            xaxis_title="Month",
            yaxis_title="Expense (₹)"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    st.subheader("🕒 Recent Expenses")

    recent_df = pd.DataFrame(
        dashboard["recent_expenses"]
    )

    if recent_df.empty:
        st.info("No recent expenses found.")
    else:

        recent_df["expense_date"] = pd.to_datetime(
            recent_df["expense_date"]
        ).dt.strftime("%d-%b-%Y")

        recent_df["amount"] = recent_df["amount"].apply(
            lambda x: f"₹{x:,.2f}"
        )

        recent_df.rename(
            columns={
                "expense_date": "Date",
                "category": "Category",
                "amount": "Amount",
                "notes": "Notes"
            },
            inplace=True
        )

        st.dataframe(
            recent_df,
            use_container_width=True,
            hide_index=True
        )