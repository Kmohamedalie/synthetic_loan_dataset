import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(page_title="Loan Data Insights", layout="wide")
sns.set_style("whitegrid")

# Title
st.title("🏦 Loan Data Generator & Explorer")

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
    return pd.DataFrame(data)

df = generate_data(n_customers, seed)

# --- Create Tabs ---
tab1, tab2 = st.tabs(["📄 Data Preview", "📊 Exploratory Analysis"])

with tab1:
    st.subheader("Dataset Preview")
    st.dataframe(df.head(100), use_container_width=True)
    
    # Download Button
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("📩 Download CSV", data=csv, file_name='loan_data.csv', mime='text/csv')

with tab2:
    st.subheader("Statistical Overview")
    
    # 1. Key Metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Avg Income", f"${df['Annual_Income'].mean():,.0f}")
    col2.metric("Avg Credit Score", int(df['Credit_Score'].mean()))
    col3.metric("Avg DTI Ratio", f"{df['DTI_Ratio'].mean():.2f}")

    st.divider()

    # 2. Distributions & Relationships
    row1_col1, row1_col2 = st.columns(2)

    with row1_col1:
        st.write("**Age vs. Credit Score**")
        fig1, ax1 = plt.subplots()
        sns.scatterplot(data=df.sample(1000), x='Age', y='Credit_Score', alpha=0.5, ax=ax1)
        st.pyplot(fig1)

    with row1_col2:
        st.write("**Feature Correlations**")
        fig2, ax2 = plt.subplots()
        corr = df.corr()
        sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", ax=ax2)
        st.pyplot(fig2)

    # 3. Boxplots for Outliers
    st.write("**Feature Ranges (Boxplots)**")
    selected_feat = st.selectbox("Select Feature to Visualize", ['Annual_Income', 'Credit_Score', 'DTI_Ratio'])
    fig3, ax3 = plt.subplots(figsize=(10, 4))
    sns.boxplot(x=df[selected_feat], color='lightgreen', ax=ax3)
    st.pyplot(fig3)
