from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

IMAGE_DIR = BASE_DIR / "static"

def calculate_score(user, outfit):

    # Mandatory conditions

    if user["gender"] != outfit["gender"]:
        return 0

    if user["hijab"] != outfit["hijab"]:
        return 0

    score = 0

    # Rule 1: Style

    if user["style"] == outfit["style"]:
        score += 25

    # Rule 2: Weather

    if user["weather"] == outfit["weather"]:
        score += 25

    # Rule 3: Occasion

    if user["occasion"] == outfit["occasion"]:
        score += 20

    # Rule 4: Color

    if user["color"] == outfit["color"]:
        score += 20

    # Rule 5: Budget

    if user["budget"] == outfit["budget"]:
        score += 10

    return score

def recommend_outfit(user, outfits):

    results = []

    for outfit in outfits:

        score = calculate_score(user, outfit)

        if score == 0:
            continue

        result = outfit.copy()

        result["score"] = score

        # Check if real image exists

        image_path = IMAGE_DIR / outfit["image"]

        result["real_image"] = image_path.is_file()

        results.append(result)

    # Best matching score first

    results.sort(
        key=lambda item: (
            item["score"],
            item["real_image"]
        ),
        reverse=True
    )

    if results:
        return results[0]

    return None
