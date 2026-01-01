def meditate(mana, max_mana, num_potions):
    while num_potions > 0:
        if max_mana > mana:
            num_potions -= 1
            mana += 1
        else:
            break
    
    return mana, num_potions