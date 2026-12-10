# Author: Caleb Nelson
# Hockey Team Statistics Scraper

# Define the TeamSeason class
class TeamSeason:
    # Initialize the TeamSeason object with the provided attributes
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

    # Calculate the goal differential for the team-season
    def calc_goal_dif(self):
        return self.goals_for - self.goals_against

    # Determine whether the team had a winning record
    def calc_winning_record(self):
        return self.win_percentage > 0.5

    # Convert the TeamSeason object to a dictionary representation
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