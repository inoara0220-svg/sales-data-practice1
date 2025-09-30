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
q10 = df['Type 1'].replace('Fire', 'Flamer')
df['Total'] = df[['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']].sum(axis=1)
q12 = df.sort_values('Total', ascending = False)
q13 = df.groupby('Legendary')['Total'].mean()
q14 = df.loc[df['Type 2'].notnull()]
df[df['Generation'] == 1].to_csv('Generation1 pokemon.csv', index = False)
