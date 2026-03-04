import pandas as pd
import matplotlib.pyplot as plt

# load in the batting data
batting = pd.read_csv('Batting.csv')

# find active players
active_players= batting[batting['AB']>0]

# group by total # of career HR for each player
batting.groupby('playerID')['HR'].sum().sort_values(ascending=False)

# compare Babe Ruth to others:
babe_ruth = batting[batting['playerID'] == 'ruthba01']

# Finding the starting and ending years for Babe Ruth:
start_year = babe_ruth['yearID'].min()
end_year = babe_ruth['yearID'].max()

# group by total HRs per year:
total_hr_by_year = batting.groupby('yearID')['HR'].sum()

# GRAPH: total hr by year
plt.figure(figsize=(10,6))
plt.plot(total_hr_by_year.index, total_hr_by_year.values)

# Adding labels
plt.title('Total Home Runs Over Time')
plt.xlabel('Year')
plt.ylabel('Total Home Runs')

plt.grid(True)
plt.show()

# Rockie's HR every year vs other teams:
# get hr per year by team:
team_hr_per_year = (
  batting
  .groupby(['yearID', 'teamID'])['HR']
  .sum()
  .reset_index()
)

# get rockie's number of HRs:
rockies_hr = (
  team_hr_per_year
  [team_hr_per_year['teamID'] == 'COL']
  .set_index('yearID')['HR']
)

# calculate the league's avg hr rate:
league_avg_hr = (
  team_hr_per_year
  .groupby('yearID')['HR']
  .mean()
)

league_avg_hr = league_avg_hr[league_avg_hr.index >= 1993]

# graph the findings!
plt.figure(figsize=(10, 6))

# graph the league:
plt.plot(league_avg_hr.index,
  league_avg_hr.values,
  label='League Average',
  color='orange',
  linestyle='--'
)

# graph the rockies:
plt.plot(
  rockies_hr.index,
  rockies_hr.values,
  label='Colorado Rockies',
  color='#33006F'
)

# add title and labels:
plt.title('Colorado Rockies Home Runs vs. League Average')
plt.xlabel('Year')
plt.ylabel('Home Runs')
plt.legend()

plt.grid(True)
plt.show()



# CALCULATING OBP: (H+BB+HBP)/(AB+BB+HBP+SF)

# Fill missing values to avoid NaN issues
batting[['BB', 'HBP', 'SF']] = batting[['BB', 'HBP', 'SF']].fillna(0)

# Create OBP column
batting['OBP'] = (
  (batting['H'] + batting['BB'] + batting['HBP']) /
  (batting['AB'] + batting['BB'] + batting['HBP'] + batting['SF'])
)

# If we got NaN due to no plate appearances, then fill with 0
batting['OBP'] = batting['OBP'].fillna(0)


# JOINING WITH SALARIES TABLE:
salaries = pd.read_csv('Salaries.csv')

# Merge salary data into batting data
batting_with_salary = batting.merge(
  salaries,
  on=['playerID', 'yearID', 'teamID'],
  how='left'
)

# calculating value of a player:
value_df = batting_with_salary[
  (batting_with_salary['salary'] > 0) &
  (batting_with_salary['OBP'] > 0) &
  (batting_with_salary['AB'] >= 200)
].copy()

# Calculate OBP per dollar
value_df['OBP_per_dollar'] = value_df['OBP'] / value_df['salary']

value_df_sorted = value_df.sort_values(
  by='OBP_per_dollar',
  ascending=False
)

value_df_sorted[[
  'playerID',
  'yearID',
  'teamID',
  'OBP',
  'salary',
  'OBP_per_dollar'
]].head()