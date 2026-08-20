import pandas as pd
df=pd.read_csv("genotype_phenotype.csv")
print(df.head())
print(df.tail())
print(df.shape)
print(df.info())
print(df.describe())
print(df["genotype"].value_counts())
print(df["age"].mean())