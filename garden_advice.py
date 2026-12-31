


#define the season advice


def get_season_advice(season: str) -> str:
    season = season.strip().lower()
    advice = {
        "summer": "Water your plants regularly and provide some shade.",
        "winter": "Protect your plants from frost with covers.",
    }
    return advice.get(season, "No advice for this season.")

# Define the plant advice 
def get_plant_advice(plant: str) -> str:
    plant = plant.strip().lower()
    advice = {
        "flower": "Use fertiliser to encourage blooms.",
        "vegetable": "Keep an eye out for pests!",
    }
    return advice.get(plant, "No advice for this type of plant.")





#apply input() to season and plant_type

def main() -> None:
    season = input("Please input the current season: ")
    plant = input("Please input your plant type: ")

    print(f"Since the season is {season}, {get_season_advice(season)}")
    print(f"Since your plant is {plant}, {get_plant_advice(plant)}")


if __name__ == "__main__":
    main()
# TODO: 
# - Add detailed comments explaining each block of code.
# - Refactor the code into functions for better readability and modularity.
