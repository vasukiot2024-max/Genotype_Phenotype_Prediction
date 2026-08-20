import pandas as pd
import matplotlib.pyplot as plt

# Read Dataset
df = pd.read_csv("genotype_phenotype.csv")

# -----------------------------
# Graph 1 - Bar Chart
# -----------------------------
genotype_count = df["genotype"].value_counts()

plt.figure(figsize=(6,4))
plt.bar(genotype_count.index, genotype_count.values)

plt.title("Genotype Distribution")
plt.xlabel("Genotype")
plt.ylabel("Number of Patients")

plt.show()

# -----------------------------
# Graph 2 - Pie Chart
# -----------------------------
plt.figure(figsize=(6,6))

plt.pie(
    genotype_count.values,
    labels=genotype_count.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Genotype Distribution")
plt.show()
# -----------------------------
# Graph 3 - Age Distribution
# -----------------------------

plt.figure(figsize=(7,5))

plt.hist(df["age"], bins=10, edgecolor="black")

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Patients")

plt.show()
# -----------------------------
# Graph 4 - Biomarker Distribution
# -----------------------------

plt.figure(figsize=(7,5))

plt.hist(df["biomarker"], bins=10, edgecolor="black")

plt.title("Biomarker Distribution")
plt.xlabel("Biomarker Value")
plt.ylabel("Number of Patients")

plt.show()
# -----------------------------
# Graph 5 - Response Time Box Plot
# -----------------------------

plt.figure(figsize=(6,5))

plt.boxplot(df["response_time"])

plt.title("Response Time Distribution")
plt.ylabel("Response Time")

plt.show()