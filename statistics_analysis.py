from scipy.stats import chi2_contingency, ttest_ind
import pandas as pd
df=pd.read_csv("genotype_phenotype.csv")
probability = df["phenotype"].mean()
print("Disease Probability:", probability)
print(df["genotype"].value_counts())
print("Average Age:",df["age"].mean())
print("Average Biomarker:", df["biomarker"].mean())
print("Average Response Time:", df["response_time"].mean())
print(df.groupby("genotype")["biomarker"].mean())
print(df.groupby("phenotype")["response_time"].mean())
print(df.corr(numeric_only=True))
# -------------------------
# Chi-Square Test
# -------------------------

table = pd.crosstab(df["genotype"], df["phenotype"])

chi2, p, dof, expected = chi2_contingency(table)

print("\n===== CHI-SQUARE TEST =====")
print("Chi-Square Value:", chi2)
print("P-Value:", p)

if p < 0.05:
    print("Significant relationship exists")
else:
    print("No significant relationship")
    # -------------------------
# T-Test
# -------------------------

healthy = df[df["phenotype"] == 0]["biomarker"]
affected = df[df["phenotype"] == 1]["biomarker"]

t_stat, p_value = ttest_ind(healthy, affected)

print("\n===== T-TEST =====")
print("T Statistic:", t_stat)
print("P Value:", p_value)

if p_value < 0.05:
    print("Biomarker values are significantly different")
else:
    print("No significant difference")