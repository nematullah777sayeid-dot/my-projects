class Country:
    def __init__(self, country_name, location, capital, historical_place=None):
        self.country_name = country_name
        self.location = location
        self.capital = capital
        self.historical_place = historical_place if historical_place is not None else []


    def __str__(self):
        places = ", " .join(self.historical_place) if self.historical_place else "None added yet"
        return f"{self.country_name} is a {self.location} country. Its capital is {self.capital} and its historical place is {places}"

    def add_place(self, new_place):
        if new_place.strip():
            self.historical_place.append(new_place)


country1 = Country("Turkey", "Europe/Asia", "Ankara", ["Hagia Sophia Grand Mosque"])
country1.add_place("Topkapi Palace")
country2 = Country("Italy", "Europe", "Rome", ["Colosseum"])
country2.add_place("Venice Canal")
country2.add_place("")
country3 = Country("Australia", "Oceania", "Canberra", ["Port Arthur Historic Site"])

for country in [country1, country2, country3]:
    print(country)
