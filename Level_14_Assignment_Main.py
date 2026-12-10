import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

from Team_Season_Class import TeamSeason

next_url = "https://www.scrapethissite.com/pages/forms/"

page_number = 1

teams = []

while next_url is not None:
    print(f"Scraping page {page_number}...")
    current_url = next_url
    response = requests.get(current_url, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    team_facts = soup.select("tr.team")

    for team in team_facts:
        team_name = team.select_one("td.name").get_text(strip=True)
        year = team.select_one("td.year").get_text(strip=True)
        wins = team.select_one("td.wins").get_text(strip=True)
        losses = team.select_one("td.losses").get_text(strip=True)
        ot_losses = team.select_one("td.ot-losses").get_text(strip=True)
        win_pct = team.select_one("td.pct").get_text(strip=True)
        goals_for = team.select_one("td.gf").get_text(strip=True)
        goals_against = team.select_one("td.ga").get_text(strip=True)
        team_season = TeamSeason(team_name, year, wins, losses, ot_losses, win_pct, goals_for, goals_against)
        teams.append(team_season)

    next_link = None
    for link in soup.select(".pagination a[href]"):
        if link.get_text(strip=True) == str(page_number + 1):
            next_link = link
            break

    if next_link is None:
        next_url = None
    else:
        next_url = urljoin(current_url, next_link["href"])
        page_number += 1

team_data = []

for team in teams:
    team_data.append(team.to_dictionary())

team_df = pd.DataFrame(team_data)
team_df.to_csv("hockey_team_statistics.csv", index=False)

print("Team-Season Summary")
print(f"Records collected: {len(teams)}")

winning_count = sum(team.calc_winning_record() for team in teams)
print(f"Team-seasons with winning records: {winning_count}")

if teams:
    most_wins = max(teams, key=lambda team: team.wins)
    highest_win_percentage = max(teams, key=lambda team: team.win_percentage)
    greatest_goal_differential = max(teams, key=lambda team: team.calc_goal_dif())

    print(
        f"Most wins: {most_wins.team_name} ({most_wins.year}) "
        f"with {most_wins.wins} wins"
    )
    print(
        f"Highest win percentage: {highest_win_percentage.team_name} "
        f"({highest_win_percentage.year}) "
        f"with {highest_win_percentage.win_percentage:.1%}"
    )
    print(
        f"Greatest goal differential: {greatest_goal_differential.team_name} "
        f"({greatest_goal_differential.year}) "
        f"with a differential of {greatest_goal_differential.calc_goal_dif():+d}"
    )

'''Level # 14 Assignment
IS 303 – Hilton
Imagine that someone has asked you to build a report showing how hockey teams have
performed over time. Create a Python program that collects historical hockey team statistics from
the following practice website:
https://www.scrapethissite.com/pages/forms/
The website contains hockey team statistics from multiple seasons and across multiple pages.
Your program should collect the information, create objects to represent the team-season records,
and produce a CSV report.
Create and use a TeamSeason class. Each object should represent one team during one season.
Your class should store information such as:
• Team name
• Year
• Wins
• Losses
• Overtime losses
• Win percentage
• Goals for
• Goals against
The class should also include methods that allow the program to:
• Calculate the team’s goal differential.
• Determine whether the team had a winning record.
• Convert the object into a dictionary for use with Pandas.
Your program should:
• Download the website using Python.
• Use Beautiful Soup to locate the statistics table.
• Continue through the available pages.
• Create one TeamSeason object for each team-season record.
• Store the objects in a list.
• Use the object methods as part of the program’s summary.
• Convert the objects into dictionaries.
• Create a Pandas DataFrame.
• Save the results to hockey_team_statistics.csv.

After collecting the information, display a brief summary that includes:
• The number of records collected.
• The number of team-seasons with winning records.
• The team-season with the most wins.
• The team-season with the highest win percentage.
• The team-season with the greatest goal differential.
Use the web-scraping techniques demonstrated in class, including requests, Beautiful Soup,
loops, functions, and pagination.
Submit:
• Your Python files.
• Your generated hockey_team_statistics.csv file.'''
