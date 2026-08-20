# Genotype–Phenotype Prediction

A Python-based machine learning project that analyzes the relationship between **genotype and phenotype** using a synthetically generated dataset. The project includes dataset generation, data analysis, visualization, and machine learning-based phenotype prediction.

## Project Overview

The objective of this project is to study how different genotype values are associated with phenotype outcomes and to build a machine learning model that can predict phenotype based on available patient-related features.

The project uses three genotype categories:

* `AA`
* `Aa`
* `aa`

The generated dataset contains patient information including:

* Patient ID
* Genotype
* Age
* Family History
* Biomarker
* Response Time
* Phenotype

## Objectives

* Generate a synthetic genotype–phenotype dataset.
* Analyze the distribution of different genotypes.
* Study the relationship between genotype and phenotype.
* Analyze biomarker and response-time patterns.
* Visualize the dataset using graphs.
* Build a machine learning model for phenotype prediction.
* Evaluate the performance of the prediction model.

## Technologies Used

* **Python**
* **Pandas** – Data processing and analysis
* **NumPy** – Numerical operations
* **Matplotlib** – Data visualization
* **Scikit-learn** – Machine learning
* **SciPy** – Statistical analysis

##  Project Structure

```text
genotype-phenotype-prediction/
│
├── genotype_phenotype.csv
├── dataset_generation.py
├── analytics.py
├── visualization.py
├── machine_learning.py
├── model_evaluation.py
├── *.png
└── README.md
```

> The exact filenames may vary depending on the final project folder.

## Dataset

The project uses a **synthetically generated dataset** for analysis and demonstration.

Genotype values are:

```text
AA
Aa
aa
```

The phenotype is represented as a binary outcome:

```text
0
1
```

Additional attributes such as age, family history, biomarker value, and response time are included for analysis and machine learning.

##  Data Analysis

The project performs analysis such as:

* Genotype distribution
* Phenotype distribution
* Disease probability
* Average biomarker values
* Average response time
* Genotype-wise analysis
* Correlation analysis
* Statistical testing

##  Visualization

Matplotlib is used to generate visualizations for understanding the dataset.

The visualizations include:

* Genotype distribution
* Phenotype distribution
* Genotype vs phenotype analysis
* Biomarker analysis
* Response-time analysis

##  Machine Learning

A **Decision Tree Classifier** is used for phenotype prediction.

The selected input features are:

```text
Genotype
Age
Biomarker
Response Time
```

The dataset is divided into:

```text
80% → Training Data
20% → Testing Data
```

The genotype values are converted into numerical values using `LabelEncoder`.

## Model Evaluation

The model is evaluated using:

* Accuracy
* Confusion Matrix
* Precision
* Recall
* F1-score

The implemented model achieved an accuracy of:

```text
1.0
```

on the reported test split.

### Confusion Matrix

```text
[[13  0]
 [ 0  7]]
```

This result is specific to the synthetic dataset and the particular train-test split used in the project.

##  How to Run

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/genotype-phenotype-prediction.git
```

### 2. Open the project folder

```bash
cd genotype-phenotype-prediction
```

### 3. Install required libraries

```bash
pip install pandas numpy matplotlib scikit-learn scipy
```

### 4. Generate the dataset

Run the dataset-generation Python file:

```bash
python dataset_generation.py
```

### 5. Perform analysis

```bash
python analytics.py
```

### 6. Generate visualizations

```bash
python visualization.py
```

### 7. Run machine learning

```bash
python machine_learning.py
```

##  Disclaimer

This project uses a **synthetically generated dataset** and is intended for educational and demonstration purposes. The results should not be interpreted as medical or clinical predictions.

##  Project

**Genotype–Phenotype Prediction**

Developed as part of an internship/project learning activity using Python, data analysis, visualization, and machine learning.
