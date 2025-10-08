import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv("m1_survey_data.csv")


sns.kdeplot(df['ConvertedComp'].dropna())
plt.title("Distribution de ConvertedComp")
plt.show()


median_salary = df['ConvertedComp'].median()
print("Médiane de ConvertedComp:", median_salary)


summary_age = df['Age'].describe(percentiles=[.25, .5, .75])
print("Résumé à cinq nombres pour Age:")
print("Min:", df['Age'].min())
print("Q1:", summary_age['25%'])
print("Médiane:", summary_age['50%'])
print("Q3:", summary_age['75%'])
print("Max:", df['Age'].max())


Q1 = df['ConvertedComp'].quantile(0.25)
Q3 = df['ConvertedComp'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR


df_no_outliers = df[(df['ConvertedComp'] >= lower_bound) & (df['ConvertedComp'] <= upper_bound)]


sns.boxplot(x=df['ConvertedComp'].dropna())
plt.title("Boxplot de ConvertedComp")
plt.show()


correlations = df.corr(numeric_only=True)['Age']
print("Corrélations avec Age:")
print(correlations)
