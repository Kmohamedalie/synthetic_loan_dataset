## Kmohamedalie/synthetic_loan_dataset — repo overview

**`Kmohamedalie/synthetic_loan_dataset`** is a small, focused repository for **generating a synthetic loan/credit dataset** (useful for credit-risk / credit-analysis demos, EDA practice, and ML prototyping). The repo description is: **“Generating synthetic loan dataset”**.

### What’s inside (master branch)
The repository currently contains three top-level files:

- **`Generation_Synthetic_Data_for_Credit_Analysis_.ipynb`**  
  A Jupyter/Colab notebook that walks through generating the synthetic dataset:
  - Imports `pandas`, `numpy`, `matplotlib`, `seaborn`
  - Sets a random seed (`np.random.seed(42)`) and uses **`n_customers = 20000`**
  - Generates base features: `Customer_ID`, `Age`, `Annual_Income` (lognormal), `Credit_Score`, `Years_at_Job`, `Existing_Loans`
  - Engineers an additional feature: `DTI_Ratio` (uniform random between 0.1 and 0.6, rounded)
  - Drops `Customer_ID` before export and writes **`loan_data.csv`**

- **`generation_synthetic_data_for_credit_analysis_.py`**  
  A Python script version exported from Colab that replicates the notebook logic (generate the same synthetic features and export `loan_data.csv`).

- **`loan_data.csv`**  
  The generated dataset (CSV) produced by the notebook/script.

### How to use / run it
If you want to regenerate the CSV locally:

1. Install dependencies (typical):
   - `pandas`, `numpy`, `matplotlib`, `seaborn`
2. Run the script:
   - `python generation_synthetic_data_for_credit_analysis_.py`
3. Output:
   - It will create/overwrite `loan_data.csv` in the repo directory.

If you prefer an interactive workflow, open and run the notebook:
- `Generation_Synthetic_Data_for_Credit_Analysis_.ipynb`

If you tell me what you mean by “write something” (e.g., a README intro, a GitHub “About” blurb, or a longer project description), I can draft text in that exact style.
