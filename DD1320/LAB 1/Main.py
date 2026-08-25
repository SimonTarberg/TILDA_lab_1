from pathlib import Path


def read_kdrama_file():
    """Läser kdramaMini.txt och printar varje rad."""
    file_path = Path(__file__).resolve().parent / "kdramaMini.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            print(line.strip())


read_kdrama_file()



class Drama:
    """Representerar en K-drama med titel, genre och år."""

    def __init__(self, name, rating, actors, viewship, rate, genre, director, writer, year, episodes, network):
        self.name = name
        self.rating = rating
        self.actors = actors
        self.viewship = viewship
        self.rate = rate
        self.genre = genre
        self.director = director
        self.writer = writer
        self.year = year
        self.episodes = episodes
        self.network = network
    def __str__(self):
        return f"{self.title} ({self.genre}, {self.year})"


