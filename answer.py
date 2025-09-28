import pandas as pd

df = pd.read_csv('pokemon_data.csv')

q1 = df[df['Type 1'] == 'Fire']
q2 = df[['Name', 'HP', 'Speed']]
q3 = df[df['HP'] > 100]
q4 = df['Legendary'].sum()
q5 = df.sort_values('Attack', ascending = False)
q6 = df['Attack'].mean()
q7 = df.groupby('Type 1')['Defense'].mean()
q8 = df.loc[df['Speed'].idxmax()]
q9 = df['Generation'].value_counts()
q9_another_way = (df.groupby('Generation').size())
df['Type 1'] = df['Type 1'].replace('Fire', 'Flamer')
df['Total'] = df[['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']].sum(axis=1)
df.sort_values(['Total'], ascending = False).head(10)
df.groupby('Legendary')['Total'].mean()
df_filtered = df[df['Type 2'].notnull()]
#print(df_filtered[['Name', 'Type 1', 'Type 2']])
df[df['Generation'] == 1].to_csv('Generation1 pokemon.csv', index=False)