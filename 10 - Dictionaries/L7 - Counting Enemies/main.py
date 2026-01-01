def count_enemies(enemy_names):
    enemies_dict = {}
    for enemy in enemy_names:
        if enemy in enemies_dict:
            enemies_dict[enemy] += 1
        else:
            enemies_dict[enemy] = 1

# This is basically a hashmap or hashset idr
        
    return enemies_dict
