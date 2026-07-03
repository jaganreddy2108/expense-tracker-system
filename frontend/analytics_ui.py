import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import date
from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph
from reportlab.lib.units import inch

API_URL = "http://127.0.0.1:8000"


def create_pdf(table_df, total_expense):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph("<b>Expense Tracker Report</b>", styles["Title"])
    )

    elements.append(
        Paragraph(f"Total Expense: ₹{total_expense:,.2f}", styles["Normal"])
    )

    elements.append(Paragraph("<br/>", styles["Normal"]))

    data = [["Category", "Amount"]]

    for _, row in table_df.iterrows():
        data.append([
            row["category"],
            f"₹{row['total']:,.2f}"
        ])

    table = Table(data, colWidths=[3 * inch, 2 * inch])

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.darkblue),
            ("TEXTCOLOR", (0,0), (-1,0), colors.white),

            ("GRID", (0,0), (-1,-1), 1, colors.grey),

            ("BACKGROUND", (0,1), (-1,-1), colors.beige),

            ("ALIGN", (1,1), (-1,-1), "RIGHT"),

            ("BOTTOMPADDING", (0,0), (-1,0), 10)
        ])
    )

    elements.append(table)

    doc.build(elements)

    buffer.seek(0)

    return buffer

def analytics_tab():

    st.markdown("""
    # 📊 Expense Analytics

    Analyze your spending habits with interactive insights.
    """)

    with st.container(border=True):

        st.subheader("📅 Select Date Range")

        col1, col2 = st.columns(2)

        with col1:
            start_date = st.date_input(
                "Start Date",
                value=date.today()
            )

        with col2:
            end_date = st.date_input(
                "End Date",
                value=date.today()
            )

    analyze = st.button(
        "🔍 Analyze Expenses",
        use_container_width=True
    )

    if analyze:

        payload = {
            "start_date": str(start_date),
            "end_date": str(end_date)
        }

        response = requests.post(
            f"{API_URL}/analytics",
            json=payload
        )

        if response.status_code != 200:
            st.error("Failed to fetch analytics.")
            return

        data = response.json()

        if len(data) == 0:
            st.warning("No expenses found.")
            return

        df = pd.DataFrame(data)

        total_expense = df["total"].sum()
        total_categories = len(df)
        total_days = (end_date - start_date).days + 1
        average = total_expense / total_days
        top_category = df.loc[df["total"].idxmax(), "category"]

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Expense", f"₹{total_expense:,.2f}")
        c2.metric("Categories", total_categories)
        c3.metric("Average / Day", f"₹{average:,.2f}")
        c4.metric(
            "🏆 Top Category",
            top_category
        )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            fig = px.pie(
                df,
                names="category",
                values="total",
                hole=0.45,
                title="🥧 Category Distribution"
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent+label"
            )

            fig.update_layout(
                template="plotly_dark",
                height=400,
                margin=dict(l=20, r=20, t=50, b=20)
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            sorted_df = df.sort_values(
                by="total",
                ascending=True
            )

            fig = px.bar(
                sorted_df,
                x="total",
                y="category",
                orientation="h",
                title="📊 Expenses by Category",
                text="total"
            )

            fig.update_traces(
                texttemplate="₹%{text:,.0f}",
                textposition="outside"
            )

            fig.update_layout(
                template="plotly_dark",
                height=400,
                margin=dict(l=20, r=20, t=50, b=20),
                xaxis_title="Expense (₹)",
                yaxis_title=""
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.info("Category-wise expense summary.")

        st.divider()

        st.subheader("📥 Export Report")
        col1, col2, col3 = st.columns(3)


        st.subheader("Category-wise Expense Summary")

        table_df = df.copy()

        table_df["total"] = table_df["total"].map(lambda x: f"₹{x:,.2f}")

        st.dataframe(
            table_df,
            use_container_width=True,
            hide_index=True
        )

        st.info("Analytics shows category-wise total expenses for the selected date range.")


        csv = table_df.to_csv(index=False).encode("utf-8")

        with col1:

            st.download_button(
                label="⬇ Download CSV",
                data=csv,
                file_name="expense_report.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        excel_buffer = BytesIO()

        with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
            table_df.to_excel(
                writer,
                index=False,
                sheet_name="Expense Summary"
            )

        excel_buffer.seek(0)

        with col2:

            st.download_button(
                label="📊 Download Excel",
                data=excel_buffer,
                file_name="expense_report.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )

        pdf_buffer = create_pdf(
            df,
            total_expense
        )

        with col3:

            st.download_button(
                label="📕 Download PDF",
                data=pdf_buffer,
                file_name="expense_report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

