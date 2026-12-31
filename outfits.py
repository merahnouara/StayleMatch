from pathlib import Path

outfits = []

BASE_DIR = Path(__file__).resolve().parent


genders = [
    "male",
    "female"
]

styles = [
    "casual",
    "classy"
]

weathers = [
    "hot",
    "cold"
]

occasions = [
    "party",
    "outing",
    "coffee",
    "university",
    "work"
]

colors = [
    "black",
    "white",
    "brown",
    "green",
    "blue",
    "grey",
    "red",
    "pink"
]

budgets = [
    "low",
    "medium",
    "high"
]


for gender in genders:

    if gender == "female":

        hijab_options = ["yes", "no"]

    else:

        hijab_options = ["no"]


    for hijab in hijab_options:

        for style in styles:

            for weather in weathers:

                for color in colors:

                    # Only these variables control the image:
                    # Gender, Hijab, Style, Weather, Color

                    filename = (
                        f"{gender}-{hijab}-"
                        f"{style}-{weather}-"
                        f"{color}.jpg"
                    )

                    image = f"images/real/{filename}"


                    for occasion in occasions:

                        for budget in budgets:

                            outfits.append({

                                "gender": gender,

                                "hijab": hijab,

                                "style": style,

                                "weather": weather,

                                "occasion": occasion,

                                "color": color,

                                "budget": budget,

                                "image": image

                            })
