def check_ingredient_match(recipe, inventory):
    to_get = []
    percent = 0
    for ingredient in recipe:
        if ingredient in inventory:
            continue
        else:
            to_get.append(ingredient)
    percent = 100.0 - ( (len(to_get) / len(recipe)) * 100)
    return percent, to_get

