import pandas as pd


data = {
    'Names' : ['Ali', 'Parsa', 'Mehdi', 'Arash'],
    'Ages' : [19, 26, 29, 20],
    'Score' : [78, 89, 65, 91]
}
df = pd.DataFrame(data, columns=['Names', 'Ages', 'Score'])
print(df)

df_names = df[['Names']]
print(df_names)

new_ages = df[['Ages']] + 5
print(new_ages)