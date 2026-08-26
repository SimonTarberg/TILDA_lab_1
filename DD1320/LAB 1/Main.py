import csv
from pathlib import Path

class Drama:
    #Metod 1: Initialize blabla
    def __init__(self, name, rating, actors, viewship, genre, director, writer, year, episodes, network):
        self.name = name
        self.rating = float(rating)
        self.actors = actors
        self.viewership = float(viewship)
        self.genre = genre
        self.director = director
        self.writer = writer
        self.year = int(year)
        self.episodes = int(episodes)
        self.network = network

    #Metod 2: Ska bestämma hur objektet ser ut när det skrivs ut
    def __str__(self):
        return f"{self.name} ({self.year}) - Betyg: {self.rating}, Genre: {self.genre}"
    
    """
    Jag har inte använd lt förr så här kommer en liten förklaring på detta.
    lt = "less than" är en innbygt funktion i python. Vad vi i princip säger här är:
    "Om någon frågar om det ena dramat är mindre än det andra, titta på enbart på deras rating" 
    """ 
    #Attributen "other" är det andra objekten som jag vill jämföra med
    #Metod 3:(Jämför vilket serie har lägst betyg)
    def __lt__(self, other):
        return self.rating < other.rating

    #Metod 4: Jag beräknar rating * viewship
    def calculate_popularity_score(self):
        return round(self.rating * self.viewership,2)

    #Metod 5: Avgör om serien är gjort 2020 eller senare
    def is_recent(self):
        return self.year >= 2020

#Läs in och skriv ut varje rad
def print_raw_file(filename):
    print("--- Läser in och skriver ut filen rad för rad ---")
    csv_path = Path(__file__).resolve().parent / filename
    with open(csv_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        for row in reader: #för varje rad i row
            print(row)

def load_dramas(filename):
    csv_path = Path(__file__).resolve().parent / filename
    drama_list = []
    with open(csv_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)  # Hoppa över första raden (header)

        for row in reader:
            #Säkerställ att raden har exakt 10 kolumner innan vi skapar objektet
            if len(row) == 10:
                #Skapar ett drama-objekt genom att packa upp listan (row) med *
                drama_obj = Drama(*row)
                drama_list.append(drama_obj)

    return drama_list

#Sökfunktionen
def search_by_genre(drama_list, search_genre): # tar in en lista av drama-objekt och en genre som sträng
    results = []
    target_genre = search_genre.lower().strip()
    for drama in drama_list:
        #Så den skulle inte bry sig om stor eller liten bokstav
        drama_genres = [genre.strip().lower() for genre in drama.genre.split(",")]
        if target_genre in drama_genres:
            results.append(drama)
    return results

#Huvudprogram
if __name__ == "__main__":
    filename = "kdrama.csv"#Kontrollera att filen verkligen heter så och ligger i samma mapp

    print_raw_file(filename) # Steg 1: Läser in och skriver ut filen rad för rad

    #Steg 3:Skapa två objekt manuellt och testa metoderna.
    print("\n--- Testa Drama klassens metoder manuellt ---")
    d1 = Drama("Test Drama 1", "9.5", "Skådis 1", "15.0", "Action", "Regissör 1", "Författare 1", "2021", "16", "SBS")
    d2 = Drama("Test Drama 2", "8.0", "Skådis 2", "10.0", "Romance", "Regissör 2", "Författare 2", "2018", "20", "KBS")

    print("Test a str metod:", d1)
    print("2. __lt__ (Har D1 lägre betyg än D2?):", d1 < d2)
    print("3. Popularitetspoäng (D1):", d1.calculate_popularity_score())
    print("4. Är D1 nyligen släppt (>=2020)?", d1.is_recent())
    print("5. Är D2 nyligen släppt (>=2020)?", d2.is_recent())
    
    #Kör steg 4
    print("\n--- Läser in hela filen till objekt ---")
    alla_draman = load_dramas(filename)
    print(f"Laddade in {len(alla_draman)} draman från filen.")
    
    #Kör steg 5
    print("\n--- Söker efter genren 'Romance' ---")
    hittade_draman = search_by_genre(alla_draman, "Romance")
    for drama in hittade_draman:
        print(drama)
    print(f"Totalt hittade draman med genren 'Romance': {len(hittade_draman)}")