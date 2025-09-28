import pandas as pd
import numpy as np
import datetime
import seaborn as sns
import matplotlib.pyplot as plt
data= pd.read_csv("WorldCupMatches.csv")
data1= pd.read_csv("WorldCupPlayers.csv")
data2=data1.merge(data,how = 'inner',on = ['MatchID','RoundID'])
data2.info()


players = data2.groupby(['RoundID','MatchID','Team Initials','Line-up','Player Name'])
print(players.first())