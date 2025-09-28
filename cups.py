import pandas as pd
import numpy as np
import datetime
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.io as pio


cups=pd.read_csv("WorldCups.csv")
cups1=cups.copy()
print(cups1.info())

num_of_cups_wins= cups1.pivot_table(index = ['Winner'], aggfunc ='size')
print(num_of_cups_wins)
df1 = pd.DataFrame(data=num_of_cups_wins.index, columns=['Winner'])
df2 = pd.DataFrame(data=num_of_cups_wins.values, columns=['Cups Wins'])
df = pd.merge(df1, df2, left_index=True, right_index=True)
df10=df.sort_values(by="Cups Wins",ascending=False)
print(df10,'\n\n')



runnerups= cups1.pivot_table(index = ['Runners-Up'], aggfunc ='size')
print(runnerups)
df1 = pd.DataFrame(data=runnerups.index, columns=['Runners-Up'])
df2 = pd.DataFrame(data=runnerups.values, columns=['Runnersup time'])
df = pd.merge(df1, df2, left_index=True, right_index=True)
df0=df.sort_values(by="Runnersup time",ascending=False)
print(df0,'\n\n')

fig_champions = px.bar(df10, x='Winner', y='Cups Wins', color='Cups Wins', title='All World Cup Winners')
fig_champions.update_yaxes(tick0=-1)
fig_champions.show()