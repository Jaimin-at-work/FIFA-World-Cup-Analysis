#FIFA

#Jaimin Gajjar
#Mail I'd: atwork.jaimin@gmail.com



import pandas as pd
import numpy as np
import datetime
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

data= pd.read_csv("WorldCupMatches.csv")
data1=data.dropna()
print(data1.head(),'\n')
print(data1.info(),'\n')

goals_home = data1['Home Team Goals'].sum()
half_time_goals_home = data1['Half-time Home Goals'].sum()
goals_away = data1['Away Team Goals'].sum()
half_time_goals_away = data1['Half-time Away Goals'].sum()

teams_home = data1.pivot_table(values=['Home Team Goals','Half-time Home Goals'],index = ['Home Team Name'], aggfunc ={'Home Team Goals': "sum", 'Half-time Home Goals': "sum"})
teams_away = data1.pivot_table(values=['Away Team Goals','Half-time Away Goals'],index = ['Away Team Name'], aggfunc ={'Away Team Goals': "sum", 'Half-time Away Goals': "sum"})

print('Total half time home goals',half_time_goals_home,'\n Total home goals',goals_home,'\n')
print('Total half time away goals',half_time_goals_away,'\n Total away goals',goals_away,'\n')

print(teams_away,'\n')
print(teams_home,'\n')

df1 = pd.DataFrame(data=teams_away.index, columns=['Away Team Name'])
df2 = pd.DataFrame(data=teams_away.values, columns=['goals','half goals'])
df = pd.merge(df1, df2, left_index=True, right_index=True)
df=df.sort_values(by="goals",ascending=False)
print(df.head(),'\n\n')
df=df.sort_values(by="half goals",ascending=False)
print(df.head(),'\n\n')

df10 = pd.DataFrame(data=teams_home.index, columns=['Home Team Name'])
df20= pd.DataFrame(data=teams_home.values, columns=['half goals','goals'])
df0= pd.merge(df10, df20, left_index=True, right_index=True)
df0=df0.sort_values(by="goals",ascending=False)
print(df0.head(),'\n')
df0=df0.sort_values(by="half goals",ascending=False)
print(df0.head(),'\n')

data2= data1.copy()
data2['winner'] = np.where((data1['Home Team Goals'] < data1['Away Team Goals']), data1['Away Team Name'], data1['Home Team Name'])

number_of_wins = data2.pivot_table(index = ['winner'], aggfunc ='size')
print(number_of_wins)
print(number_of_wins.max(),'\n')
print((number_of_wins.max()/len(data2['winner'])*100),'\n')



'''cups file'''
cups=pd.read_csv("WorldCups.csv")
cups1=cups.copy()
print(cups1.info())

df_summary_n = cups1.copy()
df_champions = df_summary_n[['Winner']].value_counts().to_frame().reset_index()
df_champions.columns = ['Team', 'Number of Titles']
print(df_champions)

fig_champions = px.bar(df_champions, x='Team', y='Number of Titles', color='Number of Titles', title='All World Cup Winners')
fig_champions.update_yaxes(tick0=-1)
fig_championsfig_champions = px.bar(df_champions, x='Team', y='Number of Titles', color='Number of Titles', title='All World Cup Winners')
fig_champions.update_yaxes(tick0=-1)
fig_champions.show()



plt.figure(figsize=(10,8))
plt.xticks(rotation=75)
sns.set_style('darkgrid')
sns.barplot(data=cups1, x='Year', y='GoalsScored', hue='QualifiedTeams', dodge=False)
plt.title('Total Number of Goals Scored per World Cup Tournament ', fontweight='bold')
plt.xlabel('Year', fontweight='bold')
plt.ylabel('Total Goals Scored', fontweight='bold')
plt.show()


df_summary_2 = cups1.copy().sort_values('QualifiedTeams', ascending=False)
df_summary_2['QualifiedTeams'] = df_summary_2['QualifiedTeams'].astype(str)
fig0 = px.bar(df_summary_2, x='Year', y='GoalsScored', color='QualifiedTeams', title='Total Goals Scored in each World Cup', width=680)
fig0.update_xaxes(type='category', categoryorder='category ascending', tickangle=-90)
fig0.show()

mean_goals_per_team_number_dict = dict([(n, round(cups1.loc[cups1['QualifiedTeams'] == n, 'GoalsScored'].mean(), 2)) for n in cups1.loc[:, 'QualifiedTeams']])
mean_goals_per_team_number = pd.DataFrame.from_dict(mean_goals_per_team_number_dict.items())
mean_goals_per_team_number.columns = ['Number of Teams', 'Average Number of Goals']
mean_goals_per_team_number = mean_goals_per_team_number.sort_values('Number of Teams', ascending=False)
print(mean_goals_per_team_number)

mean_goals_per_team_number['Number of Teams'] = mean_goals_per_team_number['Number of Teams'].astype(str)
fig1 = px.bar(mean_goals_per_team_number, x='Number of Teams', y='Average Number of Goals', color='Number of Teams', text='Average Number of Goals', title='Average Goals per Number of Participating Teams')
fig1.update_xaxes(type='category', categoryorder='category ascending')
fig1.update_traces(textposition="outside")
fig1.show()

data1= pd.read_csv("WorldCupPlayers.csv")
print((data1))
data2=data1.merge(data,how = 'inner',on = ['MatchID','RoundID'])
#print(data2)
data2.info()


players = data2.groupby(['Player Name','RoundID','MatchID','Team Initials','Line-up',])
print(players.first())

