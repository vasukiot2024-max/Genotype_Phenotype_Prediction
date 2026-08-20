import pandas as pd
print("Step 1")

from sklearn.model_selection import train_test_split
print("Step 2")

from sklearn.preprocessing import LabelEncoder
print("Step 3")

from sklearn.tree import DecisionTreeClassifier
print("Step 4")

from sklearn.metrics import accuracy_score
print("Step 5")

df = pd.read_csv("genotype_phenotype.csv")
print("Step 6")

encoder = LabelEncoder()
df["genotype"] = encoder.fit_transform(df["genotype"])
print("Step 7")

X = df[["genotype", "age", "biomarker", "response_time"]]
y = df["phenotype"]
print("Step 8")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print("Step 9")

model = DecisionTreeClassifier()
print("Step 10")

model.fit(X_train, y_train)
print("Step 11")

y_pred = model.predict(X_test)
print("Step 12")

accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy)