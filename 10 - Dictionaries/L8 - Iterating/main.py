def get_most_common_enemy(enemies_dict):
    count = float("-inf")
    most = None
    for enemy in enemies_dict:
        if enemies_dict[enemy] > count:
            count = enemies_dict[enemy]
            most = enemy

    return most

