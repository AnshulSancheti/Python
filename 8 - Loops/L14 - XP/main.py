def calculate_experience_points(level):
    total_XP = 0
    for i in range(1,level):

        total_XP += (i * 5)
    
    return total_XP
