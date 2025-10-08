import pandas as pd

dataset_url = "m1_survey_data.csv"

df = pd.read_csv(dataset_url)


print("Top 5 rows of the dataset:")
print(df.head())
print("\n" + "="*50 + "\n")


print(f"Number of rows in the dataset: {df.shape[0]}")
print(f"Number of columns in the dataset: {df.shape[1]}")
print("\n" + "="*50 + "\n")


print("Data types of each column:")
print(df.dtypes)
print("\n" + "="*50 + "\n")

print(f"Mean age of survey participants: {df['Age'].mean()}")
print("\n" + "="*50 + "\n")


print(f"Number of unique countries: {df['Country'].nunique()}")
