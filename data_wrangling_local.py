
import pandas as pd
print("✓ Bibliothèque pandas importée")


try:
    df = pd.read_csv("m1_survey_data.csv")
    print(f"✓ Données chargées : {df.shape[0]} lignes et {df.shape[1]} colonnes")
except:
    print("✗ Erreur lors du chargement du fichier")
    exit()


print("\nAperçu des données :")
print(df.head())


print("\nRecherche de doublons...")
print("Doublons complets :", df.duplicated().sum())
print("Doublons sur l'ID :", df['Respondent'].duplicated().sum())


df_clean = df.drop_duplicates()
print("\nDoublons supprimés. Nouvelles dimensions :", df_clean.shape)


print("\nValeurs manquantes par colonne :")
missing = df_clean.isnull().sum()
print(missing[missing > 0])


most_common = df_clean['WorkLoc'].mode()[0]
df_clean['WorkLoc'].fillna(most_common, inplace=True)
print("\nValeurs manquantes dans 'WorkLoc' remplacées par :", most_common)


def convertir_salaire(freq, montant):
    if freq == 'Yearly':
        return montant
    elif freq == 'Monthly':
        return montant * 12
    elif freq == 'Weekly':
        return montant * 52
    else:
        return None

df_clean['SalaireAnnuel'] = df_clean.apply(
    lambda ligne: convertir_salaire(ligne['CompFreq'], ligne['CompTotal']),
    axis=1
)


df_clean.to_csv("donnees_nettoyees.csv", index=False)
print("\n✓ Données nettoyées sauvegardées dans 'donnees_nettoyees.csv'")

# Résumé
print("\n=== RÉSUMÉ ===")
print("Nombre de lignes après nettoyage :", len(df_clean))
print("Salaire moyen :", df_clean['SalaireAnnuel'].mean())
print("Salaire médian :", df_clean['SalaireAnnuel'].median())
print(" Script terminé avec succès !")
