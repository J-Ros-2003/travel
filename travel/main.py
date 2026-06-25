cities = {"Dubai": "UAE",
          "Istanbul": "Turkey",
          "Sydney": "Australia",
          "Johannesburg": "South Africa",
          "Sao Paulo": "Brazil",
          "Toronto": "Canada",
          "Amsterdam": "Netherlands",
          "Rabat": "Morocco",
          "Mumbai": "India",
          "Madrid": "Spain",
          "Paris": "France",
          "Tokyo": "Japan",
          "New York City": "USA",
          "Moscow": "Russia",
          "Nairobi": "Kenya",
          "Warsaw": "Poland",
          "Auckland": "New Zealand",
          "Berlin": "Germany",
          "Rome": "Italy",
          "Copenhagen": "Denmark",
          "Santiago": "Chile",
          "Monterrey": "Mexico",
          "Bangkok": "Thailand",
          "Kigali": "Rwanda",
          "Kingston": "Jamaica",
          "London": "UK",
          "Seoul": "South Korea",
          "Dublin": "Ireland",
          "Lagos": "Nigeria",
          "Stockholm": "Sweden",
          "Jakarta": "Indonesia",
          "Lisbon": "Portugal",
          "Jeddah": "Saudi Arabia"}


def add_city():
    city = input("What city do you wish to add to our service? ").title()
    if city in cities:
        print("{} is already part of our service.".format(city))
    else:
        country = input("What country is {} located in? ".format(city))
        cities[city] = country


def remove_city():
    city = input("Which city do you wish to remove from our service? ").title()
    if city not in cities:
        print("{} is not part of our service!".format(city))
    else:
        del cities[city]


def find_city():
    city = input("What city do you wish to travel to? ").title()
    if city not in cities:
        print("{} is not part of our service!".format(city))
    else:
        print("You have booked a flight to {}, which is in {}".format(city, cities[city]))
        print("Safe travels!")


def all_cities():
    for city, country in cities.items():
        print("{} is located in {}.".format(city, country))


def main():
    choice = ""
    while choice != "X":
        print("Welcome to our airline travel service!")
        print("Menu:")
        print("Type A to add a city to the service.")
        print("Type R to remove a city from the service.")
        print("Type F to book a flight to any city in our service.")
        print("Type V to view all cities in the service.")
        print("Type X to exit.")
        choice = input("Enter choice here: ").upper()
        if choice == "A":
            add_city()
        elif choice == "R":
            remove_city()
        elif choice == "F":
            find_city()
        elif choice == "V":
            all_cities()
        elif choice == "X":
            print("Goodbye! Hope to see you again!")
        else:
            print("Invalid input!")


main()
