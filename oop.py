class Player:
    def __init__(self, playerName: str, playerPosition: str):
        self.playerName = playerName
        self.playerPosition = playerPosition

    def __str__(self):
        return f"{self.playerName} ({self.playerPosition})"


class NFLTeam:
    def __init__(self, teamName: str, players: list):
        self.teamName = teamName
        self.players = players

    def display(self):
        print(f"Team: {self.teamName}")
        print("Players:")
        for player in self.players:
            print(f"- {player}")


if __name__ == "__main__":
    p1 = Player("Joe Montana", "QB")
    p2 = Player("Barry Sanders", "RB")
    p3 = Player("Jerry Rice", "WR")
    p4 = Player("Graham Gano", "K")

    playerList = [p1, p2, p3, p4]

    team = NFLTeam("valencia Football", playerList)

    team.display()