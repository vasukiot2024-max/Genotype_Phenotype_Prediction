import pandas as pd
import random

n = 100

genotypes = ["AA", "Aa", "aa"]
genders = ["M", "F"]

data = []

for i in range(1, n + 1):

    patient_id = f"P{i:03d}"

    genotype = random.choice(genotypes)

    if genotype == "aa":
        phenotype = random.choices([1, 0], weights=[80, 20])[0]

    elif genotype == "Aa":
        phenotype = random.choices([1, 0], weights=[40, 60])[0]

    else:
        phenotype = random.choices([1, 0], weights=[10, 90])[0]

    if phenotype == 1:
        response_time = random.randint(15, 30)
    else:
        response_time = random.randint(5, 15)

    age = random.randint(18, 70)
    gender = random.choice(genders)
    family_history = random.choice(["Yes", "No"])
    biomarker = round(random.uniform(20, 100), 2)
    data.append({
        "patient_id":patient_id,
        "genotype":genotype,
        "phenotype":phenotype,
        "response_time":response_time,
        "age":age,
        "gender":gender,
        "family_history":family_history,
        "biomarker":biomarker,
    })
df=pd.DataFrame(data)
df.to_csv("genotype_phenotype.csv",index=False)
print("Dataset created Successfully")