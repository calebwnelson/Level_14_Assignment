class TeamSeason:
    def __init__(self, team_name, year, wins, losses, overtime_losses,
                 win_percentage, goals_for, goals_against):
        self.team_name = team_name
        self.year = int(year)
        self.wins = int(wins)
        self.losses = int(losses)
        self.overtime_losses = int(overtime_losses) if overtime_losses else None
        self.win_percentage = float(win_percentage)
        self.goals_for = int(goals_for)
        self.goals_against = int(goals_against)

    def calc_goal_dif(self):
        return self.goals_for - self.goals_against

    def calc_winning_record(self):
        return self.win_percentage > 0.5

    def to_dictionary(self):
        return {
            "Team Name": self.team_name,
            "Year": self.year,
            "Wins": self.wins,
            "Losses": self.losses,
            "Overtime Losses": self.overtime_losses,
            "Win Percentage": self.win_percentage,
            "Goals For": self.goals_for,
            "Goals Against": self.goals_against,
            "Goal Differential": self.calc_goal_dif(),
            "Winning_Record": self.calc_winning_record(),
        }
        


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
