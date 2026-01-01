# There are two types of numbers in python Integers and Floats. Integers dont have decimal and floats have a decimal



def calculate_damage(sword, arrow, spear, dagger, fireball):
    total_damage = sword + arrow + dagger + spear + fireball
    average_damage = total_damage/5
    return total_damage, average_damage


# total, average = calculate_damage (1,2,3,4,5)
# print(f"{total} {average}")