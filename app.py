from flask import (
    Flask,
    render_template,
    request,
    url_for
)

from outfits import outfits

from rule_based import recommend_outfit

app = Flask(__name__)

@app.route("/")
def home():

    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():

    gender = request.form.get(
        "gender", ""
    ).lower()

    hijab = request.form.get(
        "hijab", "no"
    ).lower()

    style = request.form.get(
        "style", ""
    ).lower()

    weather = request.form.get(
        "weather", ""
    ).lower()

    occasion = request.form.get(
        "occasion", ""
    ).lower()

    color = request.form.get(
        "color", ""
    ).lower()

    budget = request.form.get(
        "budget", ""
    ).lower()

    age = request.form.get(
        "age", type=int
    )

    # Male outfits have no hijab

    if gender == "male":

        hijab = "no"

    # User preferences

    user = {

        "gender": gender,

        "hijab": hijab,

        "style": style,

        "weather": weather,

        "occasion": occasion,

        "color": color,

        "budget": budget,

        "age": age

    }

    # Rule-Based Algorithm

    result = recommend_outfit(
        user,
        outfits
    )

    image_url = None

    if result:

        image_url = url_for(
            "static",
            filename=result["image"]
        )

        print("Selected image:", image_url)

        print("Matching score:", result["score"])

    return render_template(

        "index.html",

        result=result,

        image_url=image_url,

        user=user

    )

if __name__ == "__main__":

    app.run(debug=True)
