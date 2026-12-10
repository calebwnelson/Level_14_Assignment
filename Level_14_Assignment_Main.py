# Author: Caleb Nelson
# Hockey Team Statistics Scraper

import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from Team_Season_Class import TeamSeason

# Initialize the URL and page number
next_url = "https://www.scrapethissite.com/pages/forms/"

page_number = 1

# Initialize an empty list to store the team-season objects
teams = []

# Loop through the pages until there are no more pages to scrape
while next_url is not None:
    print(f"Scraping page {page_number}...")
    current_url = next_url
    response = requests.get(current_url, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    team_facts = soup.select("tr.team")

    # Create TeamSeason objects for each team-season record and add them to the list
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

    # Find the link to the next page
    next_link = None
    for link in soup.select(".pagination a[href]"):
        if link.get_text(strip=True) == str(page_number + 1):
            next_link = link
            break
    
    # Update the next_url for the next iteration of the loop
    if next_link is None:
        next_url = None
    else:
        next_url = urljoin(current_url, next_link["href"])
        page_number += 1

# Create a list of dictionaries from the team-season objects
team_data = []

# Convert the team-season objects to dictionaries and add them to the list
for team in teams:
    team_data.append(team.to_dictionary())

# Create a Pandas DataFrame from the list of dictionaries and save it to a CSV file
team_df = pd.DataFrame(team_data)
team_df.to_csv("hockey_team_statistics.csv", index=False)

# Display a brief summary of the collected data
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