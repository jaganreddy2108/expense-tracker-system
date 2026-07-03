import streamlit as st
import requests
import pandas as pd
from datetime import date

API_URL = "http://127.0.0.1:8000"


def add_update_tab():

    st.markdown("""
# 📝 Add / Update Expenses

Manage your daily expenses efficiently.
""")

    st.write("")

    selected_date = st.date_input(
        "📅 Expense Date",
        value=date.today()
    )

    response = requests.get(
        f"{API_URL}/expenses/{selected_date}"
    )

    if response.status_code != 200:
        st.error("Unable to fetch expenses.")
        return

    expenses = response.json()

    if len(expenses) == 0:
        expenses = [
            {
                "amount": 0,
                "category": "Food",
                "notes": ""
            }
        ]

    df = pd.DataFrame(expenses)

    st.write("")

    st.subheader("💳 Expense Entries")

    edited_df = st.data_editor(
        df,
        num_rows="dynamic",
        use_container_width=True,
        hide_index=True,
        column_config={
            "amount": st.column_config.NumberColumn(
                "💰 Amount",
                min_value=0,
                step=1
            ),
            "category": st.column_config.SelectboxColumn(
                "📂 Category",
                options=[
                    "Food",
                    "Shopping",
                    "Travel",
                    "Entertainment",
                    "Rent",
                    "Other"
                ]
            ),
            "notes": st.column_config.TextColumn(
                "📝 Notes"
            )
        }
    )

    st.write("")

    if st.button("💾 Save Expenses", use_container_width=True):

        # Remove rows with amount <= 0
        cleaned_df = edited_df[edited_df["amount"] > 0]

        payload = cleaned_df.to_dict(orient="records")

        response = requests.post(
            f"{API_URL}/expenses/{selected_date}",
            json=payload
        )

        if response.status_code == 200:
            st.success("✅ Expenses saved successfully!")
            st.rerun()
        else:
            st.error("❌ Failed to save expenses.")

        
    st.info(
        "💡 Tip: Rows with an amount of 0 are ignored when saving."
    )

