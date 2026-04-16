##python -m streamlit run "C:\Users\DigeRps\OneDrive - Thomas Cook Ltd\Desktop\Python\RD_HOTEL_Profitablity.py
import streamlit as st
import pandas as pd
import numpy as np
import io
import base64
from PIL import Image
import os
import seaborn as sns
import plotly.graph_objects as go
import plotly.express as px

# Set page config as the FIRST Streamlit command
st.set_page_config(
    page_title="RD Hotels Financial Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Initialize Session State ---
if "page" not in st.session_state:
    st.session_state.page = "DASHBOARD"

# --- Formatting Functions ---
def safe_money_format(x):
    try:
        return f"{int(float(x)):,}" if x != 0 else ""
    except:
        return str(x)

def safe_percent_format(x):
    try:
        return f"{int(round(float(x)))}%" if x != 0 else ""
    except:
        return str(x)

# --- Load Logo as Base64 ---
def get_base64_image(path):
    try:
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except Exception as e:
        st.warning(f"Could not load logo: {e}")
        return ""

logo_path = r"C:\\Users\\DigeRps\\Desktop\\Python\\RD HOTEL\\RD.png"
image_base64 = get_base64_image(logo_path)

# --- Consolidated CSS Styling ---
st.markdown(f"""
    <style>
        .top-banner {{
            background-color: #660080;
            padding: 5px 10px;
            display: flex;
            align-items: center;
        }}
        .top-banner img {{
            height: 60px;
            width: auto;
            margin-right: 16px;
        }}
        .top-banner h1 {{
            color: white;
            font-size: 22px;
            margin: 0;
        }}
        .nav-button-wrapper {{
            margin-top: 12px;
        }}
        button[kind="secondary"] {{
            width: 200px !important;
            height: 48px !important;
            border-radius: 12px !important;
            border: none !important;
            font-size: 14px !important;
            font-weight: 500 !important;
            margin-bottom: 12px !important;
            background-color: #660080 !important;
            color: white !important;
        }}
        button[kind="secondary"][data-testid="stButton"][aria-pressed="true"] {{
            background-color: #8a00b3 !important;
            border: 2px solid #ffffff !important;
        }}
        button[kind="secondary"]:hover {{
            background-color: #750099 !important;
        }}
        .table-container {{
            max-width: 100%;
            overflow-x: auto;
            max-height: 600px;
            overflow-y: auto;
            border: 1px solid #ccc;
            margin-bottom: 20px;
        }}
        table {{
            width: max-content;
            border-collapse: collapse;
            font-size: 14px;
        }}
        th {{
            background-color: #660080 !important;
            color: white !important;
            font-weight: bold;
            text-align: right;
            position: sticky;
            top: 0;
            z-index: 2;
            padding: 2px !important;
            border: 1px solid #ddd;
        }}
        th.ytd-header {{
            background-color: #FFC107 !important;
            color: black !important;
            font-weight: bold;
        }}
        th:first-child {{
            text-align: left;
        }}
        td {{
            padding: 2px !important;
            border: 1px solid #ddd;
            text-align: right;
        }}
        td:first-child {{
            text-align: left;
            position: sticky;
            left: 0;
            background-color: #f8f8f8;
            z-index: 1;
        }}
        tr.total-income, tr.total-expenditure {{
            background-color: #ffe6cc !important;
            font-weight: bold;
        }}
        tr.gop-total, tr.gop-pct {{
            background-color: #d9eaf7 !important;
            font-weight: bold;
        }}
        div[data-baseweb="select"] {{
            background-color: #F0F0F0 !important;
            border: 2px solid #660080 !important;
            border-radius: 4px !important;
        }}
        div[data-baseweb="select"] > div {{
            color: #000000 !important;
        }}
        div[data-baseweb="select"]:hover {{
            border-color: #8a00b3 !important;
        }}
        span[data-baseweb="tag"] {{
            background-color: #272272 !important;
            color: #FFFFFF !important;
        }}
        span[data-baseweb="tag"]:hover {{
            background-color: #3a3a9c !important;
        }}
        .header-container {{
            display: flex;
            justify-content: center;
            align-items: center;
            width: 100%;
            padding: 0 10px;
            position: relative;
        }}
        .header-button {{
            background-color: #fa920a !important;
            color: #FFFFFF !important;
            border: none !important;
            padding: 10px 15px !important;
            border-radius: 5px !important;
            font-size: 20px !important;
            position: absolute;
        }}
        .header-button#refresh-btn {{
            left: 10px;
        }}
        .header-button#pdf-btn {{
            right: 10px;
        }}
        .header-button:hover {{
            background-color: #d77b08 !important;
        }}
        .custom-header {{
            text-align: center;
            font-weight: bold;
            text-transform: uppercase;
            font-size: 24px;
            margin: 0 auto;
            z-index: 1;
            background-color: white;
            color: black;
            font-family: 'Copperplate', 'Papyrus', 'Herculanum', fantasy;
        }}
    </style>
    <div class="top-banner">
        <img src="data:image/png;base64,{image_base64}" alt="Logo">
        <h1>RD HOTELS (INDIA) LIMITED</h1>
    </div>
""", unsafe_allow_html=True)

# --- Sidebar Navigation ---
with st.sidebar:
    pages = ["DASHBOARD", "FLOW FUND", "SUMMARY", "F&B", "DEPARTMENTS"]
    for page in pages:
        key = page.lower().replace(" ", "_")
        is_active = st.session_state.page == page
        bg_color = "#FFB3B3" if is_active else "#d6acf5"
        text_color = "black" if is_active else "white"
        border_color = "#FF4B4B" if is_active else "#333"
        st.markdown(
            f"""
            <style>
            div[data-testid="stButton"] button[data-baseweb="button"][aria-label="{page}"] {{
                background-color: {bg_color} !important;
                color: {text_color} !important;
                border: 1px solid {border_color} !important;
                height: 48px !important;
                width: 200px !important;
                border-radius: 10px !important;
                font-weight: 600 !important;
                margin-bottom: 10px !important;
            }}
            </style>
            """,
            unsafe_allow_html=True,
        )
        if st.button(page, key=key):
            st.session_state.page = page

# --- Common Data Loading and Cleaning Function ---
@st.cache_data
def load_and_clean_data(file_path, required_cols):
    try:
        df = pd.read_excel(file_path)
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            st.error(f"Missing columns in Excel file: {', '.join(missing_cols)}")
            st.stop()
        df["GROUP_CLASS"] = df["GROUP_CLASS"].astype(str).str.strip().str.upper()
        df["MMM_YYYY"] = pd.to_datetime(df["MMM_YYYY"], format="%b-%Y", errors="coerce").dt.strftime("%b-%Y")
        df = df[df["GROUP_CLASS"].isin(["INCOME", "EXPENDITURE"])]
        for col in ["REP_VALUE", "BUDGET_VALUE", "REP_VALUE_PREV_YEAR_LACS"]:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)
        non_numeric_cols = [c for c in required_cols if c not in ["REP_VALUE", "BUDGET_VALUE", "REP_VALUE_PREV_YEAR_LACS"]]
        if df[non_numeric_cols].isnull().any().any():
            st.warning("Missing values in non-numeric columns. Excluding affected rows.")
            df = df.dropna(subset=non_numeric_cols)
        return df
    except Exception as e:
        st.error(f"Error loading Excel: {e}")
        st.stop()

# --- Page Routing ---
if st.session_state.page == "DASHBOARD":
    st.write("")
    st.markdown(
        """
        <div class="header-container">
            <button class="header-button" id="refresh-btn" onclick="location.reload()">↻</button>
            <h2 class="custom-header">VISUAL DASHBOARD</h2>
            <button class="header-button" id="pdf-btn" onclick="alert('PDF download functionality to be implemented.')">🖹</button>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: #f0f4f5 !important;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

    file_path = r"C:\\Users\\DigeRps\\Desktop\\Python\\RD HOTEL\\Pro_RD_Base.xlsx"
    required_cols = ["FY_YEAR", "FY_QTR", "BU_NAME", "DEPT_GROUP", "GROUP_CLASS", "REP_VALUE", "MMM_YYYY"]
    df = load_and_clean_data(file_path, required_cols)

    with st.container():
        col1, col2, col3, col4 = st.columns(4)
        fy_year = col1.selectbox("FY_YEAR", ["All"] + sorted(df["FY_YEAR"].dropna().unique().tolist()))
        fy_qtr = col2.selectbox("FY_QTR", ["All"] + sorted(df["FY_QTR"].dropna().unique().tolist()))
        bu_name = col3.selectbox("BU_NAME", ["All"] + sorted(df["BU_NAME"].dropna().unique().tolist()))
        dept_group = col4.selectbox("DEPT_GROUP", ["All"] + sorted(df["DEPT_GROUP"].dropna().unique().tolist()))

    filtered_df = df.copy()
    if fy_year != "All":
        filtered_df = filtered_df[filtered_df["FY_YEAR"] == fy_year]
    if fy_qtr != "All":
        filtered_df = filtered_df[filtered_df["FY_QTR"] == fy_qtr]
    if bu_name != "All":
        filtered_df = filtered_df[filtered_df["BU_NAME"] == bu_name]
    if dept_group != "All":
        filtered_df = filtered_df[filtered_df["DEPT_GROUP"] == dept_group]

    if filtered_df.empty:
        st.warning("No data available for the selected filters.")
        st.stop()

    total_income = filtered_df.loc[filtered_df["GROUP_CLASS"] == "INCOME", "REP_VALUE"].sum()
    total_expenditure = filtered_df.loc[filtered_df["GROUP_CLASS"] == "EXPENDITURE", "REP_VALUE"].sum()
    gop = total_income - total_expenditure
    total_gop_percent = (gop / total_income * 100) if total_income else 0

    def styled_kpi(label, value, gradient_from, gradient_to, icon=None):
        return f"""
        <div style="
            background: linear-gradient(135deg, {gradient_from}, {gradient_to});
            padding: 18px;
            border-radius: 20px;
            color: #fff;
            font-family: 'Segoe UI', sans-serif;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
            text-align: center;
            min-height: 100px;
        ">
            <div style="font-size: 16px; font-weight: 600; margin-bottom: 8px;">
                {'<span style="font-size: 20px; margin-right: 6px;">' + icon + '</span>' if icon else ''}
                {label}
            </div>
            <div style="font-size: 28px; font-weight: bold;">{value}</div>
        </div>
        """

    # First Row: KPI Cards
    col1, col2, col3 = st.columns(3)
    col1.markdown(styled_kpi("Total Income", f"₹{total_income:,.0f}", "#43cea2", "#185a9d", "💰"), unsafe_allow_html=True)
    col2.markdown(styled_kpi("Total Expenditure", f"₹{total_expenditure:,.0f}", "#ff416c", "#ff4b2b", "📉"), unsafe_allow_html=True)
    col3.markdown(styled_kpi("GOP %", f"{total_gop_percent:.2f}%", "#7F00FF", "#E100FF", "📊"), unsafe_allow_html=True)

    st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)

    # Data Preparation for Charts
    dept_sequence = (
        filtered_df[filtered_df["GROUP_CLASS"] == "INCOME"]
        .groupby("DEPT_GROUP")["REP_VALUE"]
        .sum()
        .sort_values(ascending=False)
        .index.tolist()
    )

    top_n = 10
    dept_sequence = dept_sequence[:top_n]

    income_df = (
        filtered_df[filtered_df["GROUP_CLASS"] == "INCOME"]
        .groupby("DEPT_GROUP")["REP_VALUE"]
        .sum()
        .reindex(dept_sequence)
        .reset_index()
    )

    exp_df = (
        filtered_df[filtered_df["GROUP_CLASS"] == "EXPENDITURE"]
        .groupby("DEPT_GROUP")["REP_VALUE"]
        .sum()
        .reindex(dept_sequence)
        .reset_index()
    )

    quarters = sorted(filtered_df["FY_QTR"].unique())
    income_exp_qtr = (
        filtered_df[filtered_df["GROUP_CLASS"].isin(["INCOME", "EXPENDITURE"])]
        .groupby(["FY_QTR", "GROUP_CLASS"])["REP_VALUE"]
        .sum()
        .reset_index()
    )

    # Month-on-Month Revenue Growth Data Preparation
    income_mom = (
        filtered_df[filtered_df["GROUP_CLASS"] == "INCOME"]
        .groupby("MMM_YYYY")["REP_VALUE"]
        .sum()
        .reset_index()
        .rename(columns={"REP_VALUE": "Income"})
    )
    expend_mom = (
        filtered_df[filtered_df["GROUP_CLASS"] == "EXPENDITURE"]
        .groupby("MMM_YYYY")["REP_VALUE"]
        .sum()
        .reset_index()
        .rename(columns={"REP_VALUE": "Expenditure"})
    )
    mom_df = income_mom.merge(expend_mom, on="MMM_YYYY", how="outer").fillna(0)
    mom_df["Revenue"] = mom_df["Income"] - mom_df["Expenditure"]
    mom_df["Date"] = pd.to_datetime(mom_df["MMM_YYYY"], format="%b-%Y")
    mom_df = mom_df.sort_values("Date")
    mom_df["MMM_YYYY"] = mom_df["MMM_YYYY"].str[-7:]  # Format as "MMM-YYYY" for display
    mom_df["Prev_Month_Revenue"] = mom_df["Revenue"].shift(1)
    mom_df["MoM_Growth_%"] = (
        np.where(
            mom_df["Prev_Month_Revenue"] != 0,
            (mom_df["Revenue"] / mom_df["Prev_Month_Revenue"] * 100).replace([np.inf, -np.inf], np.nan).fillna(0),
            0
        )
    ).round(2)
    mom_df = mom_df.dropna(subset=["Prev_Month_Revenue"])
    mom_df = mom_df.drop(columns=["Date"])

    # Second Row: Dept Group-wise Income and Expenditure Bar Charts
    col1, col2 = st.columns(2)
    with col1:
        fig1 = px.bar(
            income_df,
            x="REP_VALUE",
            y="DEPT_GROUP",
            orientation="h",
            labels={"REP_VALUE": "Income (₹)", "DEPT_GROUP": "Department Group"},
            color_discrete_sequence=sns.color_palette("Greens", len(income_df)).as_hex()
        )
        fig1.update_layout(
            title={
                'text': "Dept Group-wise INCOME",
                'y': 0.98,
                'x': 0.5,
                'xanchor': 'center',
                'yanchor': 'top'
            },
            height=300,
            margin=dict(l=20, r=20, t=50, b=20)
        )
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        fig2 = px.bar(
            exp_df,
            x="REP_VALUE",
            y="DEPT_GROUP",
            orientation="h",
            labels={"REP_VALUE": "Expenditure (₹)", "DEPT_GROUP": "Department Group"},
            color_discrete_sequence=sns.color_palette("Reds", len(exp_df)).as_hex()
        )
        fig2.update_layout(
            title={
                'text': "Dept Group-wise EXPENDITURE",
                'y': 0.98,
                'x': 0.5,
                'xanchor': 'center',
                'yanchor': 'top'
            },
            height=300,
            margin=dict(l=20, r=20, t=50, b=20)
        )
        st.plotly_chart(fig2, use_container_width=True)

    # Third Row: GOP % Gauge and Two Pie Charts
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=total_gop_percent,
            gauge={
                'axis': {'range': [-100, 100], 'tickwidth': 1},
                'bar': {'color': "#ff0000" if total_gop_percent < 0 else "#00ff00"},
                'bgcolor': "white",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [-100, 0], 'color': "#ffcccc"},
                    {'range': [0, 100], 'color': "#ccffcc"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 0
                }
            }
        ))
        gauge.update_layout(
            title={
                'text': "Total GOP %",
                'y': 0.98,
                'x': 0.5,
                'xanchor': 'center',
                'yanchor': 'top'
            },
            height=300,
            margin=dict(l=20, r=20, t=50, b=20)
        )
        st.plotly_chart(gauge, use_container_width=True)

    with col2:
        fig5 = px.pie(
            income_df,
            names="DEPT_GROUP",
            values="REP_VALUE",
            title="Dept Group-wise Income Distribution",
            color_discrete_sequence=sns.color_palette("Greens", len(income_df)).as_hex()
        )
        fig5.update_traces(textinfo="percent+label", pull=[0.1 if i == 0 else 0 for i in range(len(income_df))])
        fig5.update_layout(
            height=300,
            margin=dict(l=20, r=20, t=50, b=20)
        )
        st.plotly_chart(fig5, use_container_width=True)

    with col3:
        fig6 = px.pie(
            exp_df,
            names="DEPT_GROUP",
            values="REP_VALUE",
            title="Dept Group-wise Expenditure Distribution",
            color_discrete_sequence=sns.color_palette("Reds", len(exp_df)).as_hex()
        )
        fig6.update_traces(textinfo="percent+label", pull=[0.1 if i == 0 else 0 for i in range(len(exp_df))])
        fig6.update_layout(
            height=300,
            margin=dict(l=20, r=20, t=50, b=20)
        )
        st.plotly_chart(fig6, use_container_width=True)

    # Fourth Row: Quarter-wise Income vs Expenditure and MoM Revenue Growth
    col1, col2 = st.columns(2)
    with col1:
        income_exp_data = income_exp_qtr.rename(columns={"GROUP_CLASS": "Category", "REP_VALUE": "Amount"})
        fig4 = px.line(
            income_exp_data,
            x="FY_QTR",
            y="Amount",
            color="Category",
            labels={"FY_QTR": "Quarter", "Amount": "Amount (₹)", "Category": "Type"},
            color_discrete_map={"INCOME": "#43cea2", "EXPENDITURE": "#ff416c"}
        )
        fig4.update_traces(mode="lines+markers")
        fig4.update_layout(
            title={
                'text': "Quarter-wise INCOME vs EXPENDITURE",
                'y': 0.98,
                'x': 0.5,
                'xanchor': 'center',
                'yanchor': 'top'
            },
            height=300,
            margin=dict(l=20, r=20, t=50, b=20)
        )
        st.plotly_chart(fig4, use_container_width=True)

    with col2:
        fig7 = px.bar(
            mom_df,
            x="MMM_YYYY",
            y="MoM_Growth_%",
            labels={"MMM_YYYY": "Month-Year", "MoM_Growth_%": "MoM Revenue Growth (%)"},
            color_discrete_sequence=["#4CAF50"],
            text="MoM_Growth_%"
        )
        fig7.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="auto",
            marker=dict(line=dict(color="#000000", width=1))
        )
        fig7.update_layout(
            title={
                'text': "Month-on-Month Revenue Growth (Income - Expenditure)",
                'y': 0.98,
                'x': 0.5,
                'xanchor': 'center',
                'yanchor': 'top'
            },
            height=300,
            margin=dict(l=20, r=20, t=50, b=20),
            yaxis=dict(
                title="MoM Revenue Growth (%)",
                tickformat=".2f",
                zeroline=True,
                zerolinecolor="black",
                zerolinewidth=1
            ),
            xaxis=dict(
                title="Month-Year",
                tickangle=45
            )
        )
        st.plotly_chart(fig7, use_container_width=True)

elif st.session_state.page == "FLOW FUND":
    st.title("FLOW FUND")

    file_path = r"C:\\Users\\DigeRps\\Desktop\\Python\\RD HOTEL\\Pro_RD_Base.xlsx"
    required_cols = ["GROUP_CLASS", "DEPT_GROUP", "MMM_YYYY", "REP_VALUE", "BUDGET_VALUE", "REP_VALUE_PREV_YEAR_LACS", "FY_YEAR", "BU_NAME"]
    df = load_and_clean_data(file_path, required_cols)

    col1, col2, col3 = st.columns([1, 2, 2])
    with col1:
        selected_fy = st.selectbox("📅 Select FY_YEAR:", sorted(df["FY_YEAR"].dropna().unique()), key="flow_fund_fy")
    with col2:
        filtered_months = df[df["FY_YEAR"] == selected_fy]["MMM_YYYY"].unique()
        selected_months = st.multiselect("🗓️ Select Month(s):", sorted(filtered_months, key=lambda x: pd.to_datetime(x, format="%b-%Y")), key="flow_fund_months")
        if not selected_months:
            st.warning("Please select at least one month.")
            st.stop()
    with col3:
        bu_names = df[df["FY_YEAR"] == selected_fy]["BU_NAME"].unique()
        selected_bu = st.selectbox("🏨 Select BU_NAME:", sorted(bu_names), key="flow_fund_bu")

    df_filtered = df[(df["FY_YEAR"] == selected_fy) & (df["BU_NAME"] == selected_bu)]
    df_month = df_filtered[df_filtered["MMM_YYYY"].isin(selected_months)]
    df_ytd = df_filtered

    metric_map = {
        "REP_VALUE": "Actual",
        "BUDGET_VALUE": "Budget",
        "REP_VALUE_PREV_YEAR_LACS": "PY"
    }

    df_melt = df_month.melt(id_vars=["GROUP_CLASS", "DEPT_GROUP", "MMM_YYYY"],
                            value_vars=list(metric_map.keys()), var_name="Metric", value_name="Value")
    df_melt["Metric"] = df_melt["Metric"].map(metric_map)
    pivot = df_melt.pivot_table(index=["GROUP_CLASS", "DEPT_GROUP"],
                                columns=["MMM_YYYY", "Metric"],
                                values="Value", aggfunc="sum", fill_value=0)

    for month in selected_months:
        try:
            actual = pivot[(month, "Actual")]
            budget = pivot[(month, "Budget")]
            pivot[(month, "Actual vs Budget %")] = np.where(
                budget != 0,
                ((actual - budget) / budget * 100).replace([np.inf, -np.inf], np.nan).fillna(0).round(0).astype(int),
                0
            )
        except KeyError:
            pivot[(month, "Actual vs Budget %")] = 0

    for col in pivot.columns:
        pivot[col] = pivot[col].round(0).fillna(0).astype(int)

    final_columns = []
    for month in selected_months:
        for metric in ["Actual", "% of Total", "Budget", "PY", "Actual vs Budget %"]:
            if (month, metric) in pivot.columns or metric == "% of Total":
                final_columns.append((month, metric))

    pivot = pivot[[col for col in final_columns if col in pivot.columns]]
    pivot.columns = [f"{metric} {month}" for (month, metric) in pivot.columns]
    pivot = pivot.reset_index()

    df_ytd_melt = df_ytd.melt(id_vars=["GROUP_CLASS", "DEPT_GROUP"],
                              value_vars=list(metric_map.keys()), var_name="Metric", value_name="Value")
    df_ytd_melt["Metric"] = df_ytd_melt["Metric"].map(metric_map)
    pivot_ytd = df_ytd_melt.pivot_table(index=["GROUP_CLASS", "DEPT_GROUP"],
                                        columns="Metric",
                                        values="Value", aggfunc="sum", fill_value=0)

    try:
        actual = pivot_ytd["Actual"]
        budget = pivot_ytd["Budget"]
        pivot_ytd["Actual vs Budget %"] = np.where(
            budget != 0,
            ((actual - budget) / budget * 100).replace([np.inf, -np.inf], np.nan).fillna(0).round(0).astype(int),
            0
        )
    except KeyError:
        pivot_ytd["Actual vs Budget %"] = 0

    for col in pivot_ytd.columns:
        pivot_ytd[col] = pivot_ytd[col].round(0).fillna(0).astype(int)

    ytd_columns = ["YTD Actual", "YTD % of Total", "YTD Budget", "YTD PY", "YTD Actual vs Budget %"]
    pivot_ytd.columns = [f"YTD {col}" for col in pivot_ytd.columns]
    pivot_ytd = pivot_ytd.reset_index()

    merged_pivot = pivot.merge(pivot_ytd, on=["GROUP_CLASS", "DEPT_GROUP"], how="outer", suffixes=('', '_ytd'))
    merged_pivot.loc[merged_pivot["DEPT_GROUP"] != "", :] = merged_pivot.loc[merged_pivot["DEPT_GROUP"] != "", :].fillna(0)

    income = merged_pivot[merged_pivot["GROUP_CLASS"] == "INCOME"].copy()
    expend = merged_pivot[merged_pivot["GROUP_CLASS"] == "EXPENDITURE"].copy()
    income_display = income.drop(columns=["GROUP_CLASS"])
    expend_display = expend.drop(columns=["GROUP_CLASS"])

    def add_total_row(df, label):
        total_data = df.drop(columns="DEPT_GROUP").select_dtypes(include=[np.number]).sum()
        total_data = total_data.round(0).astype(int)
        total_row = pd.DataFrame([[label] + list(total_data)], columns=["DEPT_GROUP"] + list(total_data.index))
        return total_row

    income_total = add_total_row(income_display, "TOTAL INCOME")
    expend_total = add_total_row(expend_display, "TOTAL EXPENDITURE")

    for month in selected_months:
        actual_col = f"Actual {month}"
        if actual_col in income_display.columns:
            total_income = int(income_total[actual_col].iloc[0]) if not income_total.empty else 0
            total_expend = int(expend_total[actual_col].iloc[0]) if not expend_total.empty else 0
            income_display[f"% of Total {month}"] = np.where(
                total_income != 0,
                (income_display[actual_col] / total_income * 100).replace([np.inf, -np.inf], np.nan).fillna(0).round(0).astype(int),
                0
            )
            expend_display[f"% of Total {month}"] = np.where(
                total_expend != 0,
                (expend_display[actual_col] / total_expend * 100).replace([np.inf, -np.inf], np.nan).fillna(0).round(0).astype(int),
                0
            )
            income_total[f"% of Total {month}"] = 100 if total_income != 0 else 0
            expend_total[f"% of Total {month}"] = 100 if total_expend != 0 else 0

    total_income = int(income_total["YTD Actual"].iloc[0]) if not income_total.empty else 0
    total_expend = int(expend_total["YTD Actual"].iloc[0]) if not expend_total.empty else 0
    income_display["YTD % of Total"] = np.where(
        total_income != 0,
        (income_display["YTD Actual"] / total_income * 100).replace([np.inf, -np.inf], np.nan).fillna(0).round(0).astype(int),
        0
    )
    expend_display["YTD % of Total"] = np.where(
        total_expend != 0,
        (expend_display["YTD Actual"] / total_expend * 100).replace([np.inf, -np.inf], np.nan).fillna(0).round(0).astype(int),
        0
    )
    income_total["YTD % of Total"] = 100 if total_income != 0 else 0
    expend_total["YTD % of Total"] = 100 if total_expend != 0 else 0

    desired_order = ["DEPT_GROUP"]
    for month in selected_months:
        for metric in ["Actual", "% of Total", "Budget", "PY", "Actual vs Budget %"]:
            col_name = f"{metric} {month}"
            if col_name in income_display.columns:
                desired_order.append(col_name)
    desired_order += ytd_columns
    income_display = income_display[desired_order]
    expend_display = expend_display[desired_order]
    income_total = income_total[desired_order]
    expend_total = expend_total[desired_order]

    gop_rows = pd.DataFrame([
        {"DEPT_GROUP": "TOTAL"} | {col: "" for col in income_total.columns if col != "DEPT_GROUP"},
        {"DEPT_GROUP": "GOP %"} | {col: "" for col in income_total.columns if col != "DEPT_GROUP"}
    ])
    gop_pct_values = {}
    for month in selected_months:
        actual_col = f"Actual {month}"
        if actual_col in income_total.columns:
            total_income = int(income_total[actual_col].iloc[0]) if not income_total.empty else 0
            total_expend = int(expend_total[actual_col].iloc[0]) if not expend_total.empty else 0
            gop_val = total_income - total_expend
            gop_pct_val = ((total_income - gop_val) / total_income * 100) if total_income != 0 else 0
            gop_pct_val = int(round(gop_pct_val))
            gop_rows.loc[gop_rows["DEPT_GROUP"] == "TOTAL", actual_col] = gop_val
            gop_rows.loc[gop_rows["DEPT_GROUP"] == "GOP %", actual_col] = gop_pct_val
            gop_pct_values[month] = gop_pct_val

    gop_val = total_income - total_expend
    gop_pct_val = ((total_income - gop_val) / total_income * 100) if total_income != 0 else 0
    gop_pct_val = int(round(gop_pct_val))
    gop_rows.loc[gop_rows["DEPT_GROUP"] == "TOTAL", "YTD Actual"] = gop_val
    gop_rows.loc[gop_rows["DEPT_GROUP"] == "GOP %", "YTD Actual"] = gop_pct_val
    gop_pct_values["YTD"] = gop_pct_val

    income_groups = sorted([x for x in income_display["DEPT_GROUP"].unique() if x not in ["TOTAL INCOME", "TOTAL EXPENDITURE", "TOTAL", "GOP %"]])
    expend_groups = sorted([x for x in expend_display["DEPT_GROUP"].unique() if x not in ["TOTAL INCOME", "TOTAL EXPENDITURE", "TOTAL", "GOP %"]])
    row_order = income_groups + ["TOTAL INCOME"] + expend_groups + ["TOTAL EXPENDITURE", "", "TOTAL", "GOP %"]

    final_dfs = []
    for group in income_groups:
        df_group = income_display[income_display["DEPT_GROUP"] == group]
        if not df_group.empty:
            final_dfs.append(df_group)
    if not income_total.empty:
        final_dfs.append(income_total)
    for group in expend_groups:
        df_group = expend_display[expend_display["DEPT_GROUP"] == group]
        if not df_group.empty:
            final_dfs.append(df_group)
    if not expend_total.empty:
        final_dfs.append(expend_total)
    blank_row = pd.DataFrame([["" for _ in income_total.columns]], columns=income_total.columns)
    final_dfs.append(blank_row)
    final_dfs.append(gop_rows[gop_rows["DEPT_GROUP"] == "TOTAL"])
    final_dfs.append(gop_rows[gop_rows["DEPT_GROUP"] == "GOP %"])
    final_df = pd.concat(final_dfs, ignore_index=True)

    blank_row_index = final_df[final_df["DEPT_GROUP"] == ""].index
    for col in final_df.columns:
        if col != "DEPT_GROUP":
            final_df.loc[blank_row_index, col] = ""

    for col in final_df.columns:
        if col != "DEPT_GROUP" and "% of Total" not in col:
            final_df[col] = pd.to_numeric(final_df[col], errors="coerce").fillna(0).astype(int)

    blank_row_index = final_df[final_df["DEPT_GROUP"] == ""].index
    gop_row_indices = final_df[final_df["DEPT_GROUP"].isin(["TOTAL", "GOP %"])].index
    for col in final_df.columns:
        if col != "DEPT_GROUP" and "% of Total" in col:
            final_df.loc[blank_row_index, col] = ""
            final_df.loc[gop_row_indices, col] = ""

    display_df = final_df.copy()
    for col in display_df.columns:
        if col != "DEPT_GROUP":
            if "vs Budget %" in col or "% of Total" in col:
                display_df[col] = display_df[col].apply(lambda x: safe_percent_format(x) if x != "" else "")
            elif "Actual" in col and display_df["DEPT_GROUP"].eq("GOP %").any():
                display_df[col] = display_df.apply(
                    lambda x: safe_percent_format(x[col]) if x["DEPT_GROUP"] == "GOP %" and x[col] != "" else 
                              safe_money_format(x[col]) if x[col] != "" else "", axis=1)
            else:
                display_df[col] = display_df[col].apply(lambda x: safe_money_format(x) if x != "" else "")

    def highlight_rows(row):
        name = str(row["DEPT_GROUP"]).strip().upper()
        if name in ["TOTAL INCOME", "TOTAL EXPENDITURE"]:
            return ['background-color: #ffe6cc; font-weight: bold'] * len(row)
        elif name in ["TOTAL", "GOP %"]:
            return ['background-color: #d9eaf7; font-weight: bold'] * len(row)
        else:
            return [''] * len(row)

    def add_row_classes(html):
        html = html.replace('<tr>', '<tr class="">')
        html = html.replace('<tr><td>TOTAL INCOME</td>', '<tr class="total-income"><td>TOTAL INCOME</td>')
        html = html.replace('<tr><td>TOTAL EXPENDITURE</td>', '<tr class="total-expenditure"><td>TOTAL EXPENDITURE</td>')
        html = html.replace('<tr><td>TOTAL</td>', '<tr class="gop-total"><td>TOTAL</td>')
        html = html.replace('<tr><td>GOP %</td>', '<tr class="gop-pct"><td>GOP %</td>')
        html = html.replace('<tr><td></td>', '<tr class=""><td></td>')
        for col in ytd_columns:
            html = html.replace(f'<th>{col}</th>', f'<th class="ytd-header">{col}</th>')
        return html

    styled = display_df.style.apply(highlight_rows, axis=1).hide(axis="index")
    st.markdown('<div class="table-container">', unsafe_allow_html=True)
    st.markdown(add_row_classes(styled.to_html(escape=False)), unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    excel_df = final_df.copy()
    for month in selected_months:
        actual_col = f"Actual {month}"
        if actual_col in excel_df.columns:
            excel_df.loc[excel_df["DEPT_GROUP"] == "GOP %", actual_col] = \
                pd.to_numeric(excel_df.loc[excel_df["DEPT_GROUP"] == "GOP %", actual_col], errors="coerce").div(100.0)
    excel_df.loc[excel_df["DEPT_GROUP"] == "GOP %", "YTD Actual"] = \
        pd.to_numeric(excel_df.loc[excel_df["DEPT_GROUP"] == "GOP %", "YTD Actual"], errors="coerce").div(100.0)
    excel_df.replace([np.nan, np.inf, -np.inf], "", inplace=True)

    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        workbook = writer.book
        worksheet = workbook.add_worksheet("Summary")
        writer.sheets["Summary"] = worksheet

        title_format = workbook.add_format({'bold': True, 'font_color': 'white', 'bg_color': '#660080'})
        header_format = workbook.add_format({'bold': True, 'bg_color': '#660080', 'color': 'white', 'align': 'right'})
        ytd_header_format = workbook.add_format({'bold': True, 'bg_color': '#FFC107', 'color': 'black', 'align': 'right'})
        header_format.set_align('vcenter')
        ytd_header_format.set_align('vcenter')
        total_format = workbook.add_format({'bg_color': '#ffe6cc', 'bold': True})
        gop_format = workbook.add_format({'bg_color': '#d9eaf7', 'bold': True})
        number_format = workbook.add_format({'num_format': '#,##0', 'align': 'right'})
        percent_format = workbook.add_format({'num_format': '0%', 'align': 'right'})
        total_number_format = workbook.add_format({'bg_color': '#ffe6cc', 'bold': True, 'num_format': '#,##0', 'align': 'right'})
        total_percent_format = workbook.add_format({'bg_color': '#ffe6cc', 'bold': True, 'num_format': '0%', 'align': 'right'})
        gop_number_format = workbook.add_format({'bg_color': '#d9eaf7', 'bold': True, 'num_format': '#,##0', 'align': 'right'})
        gop_percent_format = workbook.add_format({'bg_color': '#d9eaf7', 'bold': True, 'num_format': '0%', 'align': 'right'})

        if os.path.exists(logo_path):
            worksheet.insert_image('A1', logo_path, {'x_scale': 0.3, 'y_scale': 0.3})
        else:
            st.warning("Logo file not found. Skipping logo insertion in Excel.")

        worksheet.merge_range('B1:D1', "RD HOTELS (INDIA) LIMITED", title_format)
        worksheet.write('A3', 'Selected FY_YEAR:', header_format)
        worksheet.write('B3', selected_fy)
        worksheet.write('A4', 'Selected Month(s):', header_format)
        worksheet.write('B4', ', '.join(selected_months))
        worksheet.write('A5', 'Selected BU_NAME:', header_format)
        worksheet.write('B5', selected_bu)

        for col_num, value in enumerate(excel_df.columns):
            cell_format = ytd_header_format if value in ytd_columns else header_format
            worksheet.write(7, col_num, value, cell_format)
        for row_num, row in enumerate(excel_df.itertuples(index=False), start=8):
            group = str(row[0]).strip().upper()
            for col_num, cell in enumerate(row):
                if col_num == 0:
                    cell_format = total_format if group in ["TOTAL INCOME", "TOTAL EXPENDITURE"] else \
                                 gop_format if group in ["TOTAL", "GOP %"] else None
                else:
                    if "vs Budget %" in excel_df.columns[col_num] or "% of Total" in excel_df.columns[col_num] or \
                       (group == "GOP %" and ("Actual" in excel_df.columns[col_num] or "YTD Actual" in excel_df.columns[col_num])):
                        cell_format = total_percent_format if group in ["TOTAL INCOME", "TOTAL EXPENDITURE"] else \
                                     gop_percent_format if group in ["TOTAL", "GOP %"] else \
                                     percent_format
                    else:
                        cell_format = total_number_format if group in ["TOTAL INCOME", "TOTAL EXPENDITURE"] else \
                                     gop_number_format if group in ["TOTAL", "GOP %"] else \
                                     number_format
                worksheet.write(row_num, col_num, cell, cell_format)

        for i, col in enumerate(excel_df.columns):
            column_len = max(excel_df[col].astype(str).map(len).max(), len(col)) + 2
            worksheet.set_column(i, i, column_len)

    output.seek(0)
    st.download_button(
        label="\u2b07\ufe0f Export to Excel",
        data=output,
        file_name="Fund_Summary_By_Month.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

elif st.session_state.page == "SUMMARY":
    st.title("SUMMARY")

    file_path = r"C:\\Users\\DigeRps\\Desktop\\Python\\RD HOTEL\\Pro_RD_Base.xlsx"
    required_cols = ["GROUP_CLASS", "LEDGER_GROUP", "SUBLEDGER_NAME", "MMM_YYYY", "REP_VALUE", "BUDGET_VALUE", "REP_VALUE_PREV_YEAR_LACS", "FY_YEAR", "BU_NAME"]
    df = load_and_clean_data(file_path, required_cols)

    df["LEDGER_GROUP"] = df["LEDGER_GROUP"].astype(str).str.strip().str.upper()
    df["SUBLEDGER_NAME"] = df["SUBLEDGER_NAME"].astype(str).str.strip().str.upper()

    col1, col2, col3 = st.columns([1, 2, 2], gap="small")
    with col1:
        selected_fy = st.selectbox("\U0001F4C5 Select FY_YEAR:", sorted(df["FY_YEAR"].dropna().unique()))
    with col2:
        filtered_months = df[df["FY_YEAR"] == selected_fy]["MMM_YYYY"].unique()
        selected_months = st.multiselect("\U0001F5D3️ Select Month(s):", sorted(filtered_months, key=lambda x: pd.to_datetime(x, format="%b-%Y")))
        if not selected_months:
            st.warning("Please select at least one month.")
            st.stop()
    with col3:
        bu_names = df[df["FY_YEAR"] == selected_fy]["BU_NAME"].unique()
        selected_bu = st.selectbox("\U0001F3E8 Select BU_NAME:", sorted(bu_names))

    df_filtered = df[(df["FY_YEAR"] == selected_fy) & (df["BU_NAME"] == selected_bu)]
    df_month = df_filtered[df_filtered["MMM_YYYY"].isin(selected_months)]
    df_ytd = df_filtered.copy()

    metric_map = {
        "REP_VALUE": "Actual",
        "BUDGET_VALUE": "Budget",
        "REP_VALUE_PREV_YEAR_LACS": "PY"
    }

    df_melt = df_month.melt(id_vars=["GROUP_CLASS", "LEDGER_GROUP", "SUBLEDGER_NAME", "MMM_YYYY"],
                            value_vars=list(metric_map.keys()), var_name="Metric", value_name="Value")
    df_melt["Metric"] = df_melt["Metric"].map(metric_map)
    pivot = df_melt.pivot_table(index=["GROUP_CLASS", "LEDGER_GROUP", "SUBLEDGER_NAME"],
                                columns=["MMM_YYYY", "Metric"],
                                values="Value", aggfunc="sum", fill_value=0)

    for month in selected_months:
        try:
            actual = pivot[(month, "Actual")]
            budget = pivot[(month, "Budget")]
            pivot[(month, "Actual vs Budget %")] = np.where(
                budget != 0,
                ((actual - budget) / budget * 100).replace([np.inf, -np.inf], np.nan).fillna(0).round(0).astype(int),
                0
            )
        except KeyError:
            pivot[(month, "Actual vs Budget %")] = 0

    pivot.columns = [f"{metric} {month}" for (month, metric) in pivot.columns]
    pivot.reset_index(inplace=True)

    df_ytd_melt = df_ytd.melt(id_vars=["GROUP_CLASS", "LEDGER_GROUP", "SUBLEDGER_NAME"],
                              value_vars=list(metric_map.keys()), var_name="Metric", value_name="Value")
    df_ytd_melt["Metric"] = df_ytd_melt["Metric"].map(metric_map)
    pivot_ytd = df_ytd_melt.pivot_table(index=["GROUP_CLASS", "LEDGER_GROUP", "SUBLEDGER_NAME"],
                                        columns="Metric",
                                        values="Value", aggfunc="sum", fill_value=0)

    try:
        actual = pivot_ytd["Actual"]
        budget = pivot_ytd["Budget"]
        pivot_ytd["Actual vs Budget %"] = np.where(
            budget != 0,
            ((actual - budget) / budget * 100).replace([np.inf, -np.inf], np.nan).fillna(0).round(0).astype(int),
            0
        )
    except KeyError:
        pivot_ytd["Actual vs Budget %"] = 0

    pivot_ytd.columns = [f"YTD {col}" for col in pivot_ytd.columns]
    pivot_ytd.reset_index(inplace=True)

    merged_pivot = pivot.merge(pivot_ytd, on=["GROUP_CLASS", "LEDGER_GROUP", "SUBLEDGER_NAME"], how="outer").fillna(0)

    col1, col2 = st.columns(2, gap="small")

    with col1:
        with st.expander("🟩 Expand Income Sections"):
            income_checkboxes = {
                lg: st.checkbox(f"Show {lg.title()}", key=f"income_{lg}")
                for lg in merged_pivot[merged_pivot["GROUP_CLASS"] == "INCOME"]["LEDGER_GROUP"].unique()
            }

    with col2:
        with st.expander("🟥 Expand Expenditure Sections"):
            expend_checkboxes = {
                lg: st.checkbox(f"Show {lg.title()}", key=f"expend_{lg}")
                for lg in merged_pivot[merged_pivot["GROUP_CLASS"] == "EXPENDITURE"]["LEDGER_GROUP"].unique()
            }

    final_blank_row = {col: "" for col in merged_pivot.columns if col not in ["GROUP_CLASS"]}
    final_blank_row["LEDGER_GROUP"] = " "
    final_blank_row["SUBLEDGER_NAME"] = " "

    final_rows = []
    for grp in ["INCOME", "EXPENDITURE"]:
        grp_data = merged_pivot[merged_pivot["GROUP_CLASS"] == grp]
        ledger_groups = grp_data["LEDGER_GROUP"].unique()
        for lg in ledger_groups:
            rows = grp_data[grp_data["LEDGER_GROUP"] == lg]
            if (grp == "INCOME" and income_checkboxes.get(lg)) or (grp == "EXPENDITURE" and expend_checkboxes.get(lg)):
                for _, row in rows.iterrows():
                    row_dict = row.drop(labels=["GROUP_CLASS"]).to_dict()
                    final_rows.append(row_dict)
            subtotal = rows.drop(columns=["GROUP_CLASS", "LEDGER_GROUP", "SUBLEDGER_NAME"]).sum(numeric_only=True).to_dict()
            subtotal_label = f"{lg.title()} ."
            subtotal_row = {"LEDGER_GROUP": subtotal_label, "SUBLEDGER_NAME": ""}
            subtotal_row.update(subtotal)
            final_rows.append(subtotal_row)
        grp_subtotal = grp_data.drop(columns=["GROUP_CLASS", "LEDGER_GROUP", "SUBLEDGER_NAME"]).sum(numeric_only=True).to_dict()
        subtotal_label = "Total Income" if grp == "INCOME" else "Total Expenditure"
        subtotal_row = {"LEDGER_GROUP": subtotal_label, "SUBLEDGER_NAME": ""}
        subtotal_row.update(grp_subtotal)
        final_rows.append(subtotal_row)

    final_rows.append({"LEDGER_GROUP": "", "SUBLEDGER_NAME": ""})

    income_total = merged_pivot[merged_pivot["GROUP_CLASS"] == "INCOME"].drop(columns=["GROUP_CLASS", "LEDGER_GROUP", "SUBLEDGER_NAME"]).sum(numeric_only=True)
    expend_total = merged_pivot[merged_pivot["GROUP_CLASS"] == "EXPENDITURE"].drop(columns=["GROUP_CLASS", "LEDGER_GROUP", "SUBLEDGER_NAME"]).sum(numeric_only=True)
    total_row = {"LEDGER_GROUP": "TOTAL", "SUBLEDGER_NAME": ""}
    total_row.update((income_total - expend_total).round(0).astype(int).to_dict())
    gop_row = {"LEDGER_GROUP": "GOP %", "SUBLEDGER_NAME": ""}
    for col in total_row:
        if col not in ["LEDGER_GROUP", "SUBLEDGER_NAME"]:
            inc = income_total.get(col, 0)
            total = total_row[col]
            gop_row[col] = int(round(((inc - total) / inc * 100))) if inc != 0 else 0
    final_rows.extend([total_row, gop_row])

    final_df = pd.DataFrame(final_rows)

    display_df = final_df.copy()
    for col in display_df.columns:
        if col not in ["LEDGER_GROUP", "SUBLEDGER_NAME"]:
            if "vs Budget %" in col or "% of Total" in col:
                display_df[col] = display_df[col].apply(lambda x: safe_percent_format(x) if x != "" else "")
            else:
                display_df[col] = display_df[col].apply(lambda x: safe_money_format(x) if x != "" else "")

    def highlight_rows(row):
        name = str(row.get("LEDGER_GROUP", "") or "").upper()
        if name in ["TOTAL INCOME", "TOTAL EXPENDITURE"]:
            return ['background-color: #d9f2d9; font-weight: bold'] * len(row)
        elif name.endswith("."):
            return ['background-color: #ffe6cc; font-weight: bold'] * len(row)
        elif name in ["TOTAL", "GOP %"]:
            return ['background-color: #d9eaf7; font-weight: bold'] * len(row)
        else:
            return [''] * len(row)

    styled = display_df.style.apply(highlight_rows, axis=1).hide(axis="index")
    st.markdown('<div class="table-container">', unsafe_allow_html=True)
    st.markdown(styled.to_html(escape=False), unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        workbook = writer.book
        worksheet = workbook.add_worksheet("Summary")
        writer.sheets["Summary"] = worksheet

        header_format = workbook.add_format({'bold': True, 'bg_color': '#d9d9d9', 'border': 1})
        money_format = workbook.add_format({'num_format': '#,##0', 'border': 1})
        percent_format = workbook.add_format({'num_format': '0%', 'border': 1})
        total_format = workbook.add_format({'bg_color': '#d9f2d9', 'bold': True, 'border': 1})
        subtotal_format = workbook.add_format({'bg_color': '#ffe6cc', 'bold': True, 'border': 1})
        gop_format = workbook.add_format({'bg_color': '#d9eaf7', 'bold': True, 'border': 1})
        normal_format = workbook.add_format({'border': 1})
        title_format = workbook.add_format({'bold': True, 'font_size': 16, 'align': 'center', 'valign': 'vcenter', 'bg_color': '#4F81BD', 'font_color': 'white'})

        if os.path.exists(logo_path):
            worksheet.insert_image("A1", logo_path, {'x_scale': 0.4, 'y_scale': 0.4})

        worksheet.merge_range("C1:H2", "HOTEL RD PVT LTD", title_format)

        worksheet.write("A4", "FY_YEAR:", header_format)
        worksheet.write("B4", selected_fy, normal_format)
        worksheet.write("A5", "BU_NAME:", header_format)
        worksheet.write("B5", selected_bu, normal_format)
        worksheet.write("A6", "Selected Months:", header_format)
        worksheet.write("B6", ", ".join(selected_months), normal_format)

        start_row = 8
        for col_idx, col in enumerate(display_df.columns):
            worksheet.write(start_row, col_idx, col, header_format)

        for row_idx, row in display_df.iterrows():
            excel_row = start_row + 1 + row_idx
            lg_val = str(row["LEDGER_GROUP"]).strip().upper()
            if lg_val in ["TOTAL INCOME", "TOTAL EXPENDITURE"]:
                row_fmt = total_format
            elif lg_val.endswith("."):
                row_fmt = subtotal_format
            elif lg_val in ["TOTAL", "GOP %"]:
                row_fmt = gop_format
            else:
                row_fmt = normal_format

            for col_idx, val in enumerate(row):
                col_name = display_df.columns[col_idx]
                if pd.isnull(val) or val in [np.inf, -np.inf]:
                    worksheet.write(excel_row, col_idx, "", row_fmt)
                elif isinstance(val, (int, float)):
                    if "%" in col_name:
                        worksheet.write_number(excel_row, col_idx, val / 100, percent_format if row_fmt == normal_format else row_fmt)
                    else:
                        worksheet.write_number(excel_row, col_idx, val, money_format if row_fmt == normal_format else row_fmt)
                else:
                    worksheet.write(excel_row, col_idx, val, row_fmt)

        worksheet.set_column(0, len(display_df.columns) - 1, 18)

    output.seek(0)
    st.download_button(
        label="⬇️ Export to Excel",
        data=output,
        file_name="Summary_Report_RD.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

elif st.session_state.page == "F&B":
    st.title("Food & Beverage Analysis")
    st.write("This page is under development. Please check back later.")

elif st.session_state.page == "DEPARTMENTS":
    st.title("Departments Analysis")
    st.write("This page is under development. Please check back later.")