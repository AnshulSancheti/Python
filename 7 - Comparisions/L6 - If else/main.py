# An if statement can be followed by zero or more elif (which stands for "else if") statements, 
# which can be followed by zero or one else statements.



def player_status(health):
    if health > 5:
        return "healthy"
    elif health <= 0:
        return "dead"
    else:
        return "injured"
