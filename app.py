import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(page_title="Loan Data Generator", layout="wide")
sns.set_style("whitegrid")

# Title and Description
st.title("🏦 Synthetic Loan Data Generator")
st.markdown("""
This app generates synthetic customer data for loan modeling. 
Adjust the parameters in the sidebar to change the dataset size and distribution.
""")

# --- Sidebar Configuration ---
st.sidebar.header("Data Parameters")
n_customers = st.sidebar.slider("Number of Customers", min_value=1000, max_value=50000, value=20000, step=1000)
seed = st.sidebar.number_input("Random Seed", value=42)

# --- Data Generation Logic ---
@st.cache_data # Caches data so it doesn't re-run on every toggle
def generate_data(n, seed_val):
    np.random.seed(seed_val)
    
    data = {
        'Customer_ID': range(1001, 1001 + n),
        'Age': np.random.randint(18, 75, size=n),
        'Annual_Income': np.random.lognormal(mean=11, sigma=0.5, size=n).astype(int),
        'Credit_Score': np.random.randint(300, 850, size=n),
        'Years_at_Job': np.random.randint(0, 40, size=n),
        'Existing_Loans': np.random.randint(0, 5, size=n),
        'DTI_Ratio': np.round(np.random.uniform(0.1, 0.6, size=n), 2)
    }
    return pd.DataFrame(data)

# Generate the data
df = generate_data(n_customers, seed)

# --- Dashboard Layout ---
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Data Preview")
    st.dataframe(df.head(100), use_container_width=True)
    st.write(f"**Total Records:** {n_customers}")

with col2:
    st.subheader("Income Distribution")
    fig, ax = plt.subplots()
    sns.histplot(df['Annual_Income'], bins=30, kde=True, ax=ax, color='skyblue')
    ax.set_title("Distribution of Annual Income")
    st.pyplot(fig)

# --- Export Section ---
st.divider()
st.subheader("Download Dataset")

# Prepare data for export (dropping ID)
df_export = df.drop(columns=['Customer_ID'])
csv = df_export.to_csv(index=False).encode('utf-8')

st.download_button(
    label="📩 Download loan_data.csv",
    data=csv,
    file_name='loan_data.csv',
    mime='text/csv',
)

st.success(f"Generated {n_customers} records successfully!")