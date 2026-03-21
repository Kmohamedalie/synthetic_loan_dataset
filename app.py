import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(page_title="Loan Approval Simulator", layout="wide")
sns.set_style("whitegrid")

import streamlit as st

# Bulletproof CSS to swap the sidebar toggle icon across all Streamlit versions
hamburger_css = """
<style>
/* 1. Hide the default Streamlit SVG arrow for ALL possible versions */
[data-testid="collapsedControl"] svg,
[data-testid="stSidebarCollapsedControl"] svg,
[data-testid="stBaseButton-headerNoPadding"] svg,
[data-testid="baseButton-header"] svg {
    display: none !important;
}

/* 2. Insert the universal hamburger icon (☰) */
[data-testid="collapsedControl"]::before,
[data-testid="stSidebarCollapsedControl"]::before,
[data-testid="stBaseButton-headerNoPadding"]::before,
[data-testid="baseButton-header"]::before {
    content: "☰";
    font-size: 24px;
    font-weight: bold;
    color: currentColor;
    line-height: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    padding-top: 4px; /* Minor adjustment to perfectly center it */
}
</style>
"""

# Inject the CSS into the app
st.markdown(hamburger_css, unsafe_allow_html=True)

# Title
st.title("🏦 Loan Data Generator & Approval Simulator")

# --- Sidebar ---
st.sidebar.header("Data Settings")
n_customers = st.sidebar.slider("Number of Customers", 1000, 50000, 20000)
seed = st.sidebar.number_input("Random Seed", value=42)

@st.cache_data
def generate_data(n, seed_val):
    np.random.seed(seed_val)
    data = {
        'Age': np.random.randint(18, 75, size=n),
        'Annual_Income': np.random.lognormal(11, 0.5, size=n).astype(int),
        'Credit_Score': np.random.randint(300, 850, size=n),
        'Years_at_Job': np.random.randint(0, 40, size=n),
        'Existing_Loans': np.random.randint(0, 5, size=n),
        'DTI_Ratio': np.round(np.random.uniform(0.1, 0.6, size=n), 2)
    }
    df = pd.DataFrame(data)
    
    # --- ADDING LOAN APPROVAL LOGIC ---
    # Logic: Approved if (Credit Score > 650 AND DTI < 0.4) OR (Income > 100k AND Credit Score > 600)
    cond1 = (df['Credit_Score'] > 650) & (df['DTI_Ratio'] < 0.45)
    cond2 = (df['Annual_Income'] > 90000) & (df['Credit_Score'] > 600)
    
    df['Loan_Status'] = np.where(cond1 | cond2, 'Approved', 'Rejected')
    return df

df = generate_data(n_customers, seed)

# --- Create Tabs ---
tab1, tab2, tab3 = st.tabs(["📄 Data Preview", "📊 Exploratory Analysis", "🤖 Approval Logic"])

with tab1:
    st.subheader("Dataset Preview")
    st.dataframe(df.head(100), use_container_width=True)
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("📩 Download CSV", data=csv, file_name='loan_data.csv', mime='text/csv')

with tab2:
    st.subheader("Statistical Overview")
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Avg Income", f"${df['Annual_Income'].mean():,.0f}")
    col2.metric("Avg Credit Score", int(df['Credit_Score'].mean()))
    col3.metric("Avg DTI Ratio", f"{df['DTI_Ratio'].mean():.2f}")
    
    # Calculate Approval Rate
    app_rate = (df['Loan_Status'] == 'Approved').mean() * 100
    col4.metric("Approval Rate", f"{app_rate:.1f}%")

    st.divider()

    # Distributions & Relationships
    row1_col1, row1_col2 = st.columns(2)

    with row1_col1:
        st.write("**Approval Status by Credit Score**")
        fig1, ax1 = plt.subplots()
        sns.kdeplot(data=df, x='Credit_Score', hue='Loan_Status', fill=True, common_norm=False, ax=ax1)
        st.pyplot(fig1)

    with row1_col2:
        st.write("**Feature Correlations**")
        fig2, ax2 = plt.subplots()
        # Convert Status to numeric for heatmap
        temp_df = df.copy()
        temp_df['Loan_Status'] = temp_df['Loan_Status'].map({'Approved': 1, 'Rejected': 0})
        sns.heatmap(temp_df.corr(), annot=True, cmap='RdYlGn', fmt=".2f", ax=ax2)
        st.pyplot(fig2)

with tab3:
    st.subheader("How are loans approved?")
    st.info("""
    **The Simulation Logic:**
    A loan is marked as **Approved** if it meets one of these criteria:
    1. **Credit Strength:** Credit Score > 650 AND Debt-to-Income (DTI) < 0.45.
    2. **High Earner:** Annual Income > $90,000 AND Credit Score > 600.
    """)
    
    # Interaction: Test a custom customer
    st.write("### Test the Logic")
    c1, c2, c3 = st.columns(3)
    test_income = c1.number_input("Annual Income", value=50000)
    test_score = c2.slider("Credit Score", 300, 850, 700)
    test_dti = c3.slider("DTI Ratio", 0.1, 0.6, 0.3)
    
    is_approved = (test_score > 650 and test_dti < 0.45) or (test_income > 90000 and test_score > 600)
    
    if is_approved:
        st.success("✅ Result: Approved")
    else:
        st.error("❌ Result: Rejected")
