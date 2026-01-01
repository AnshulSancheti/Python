def unlock_achievement(before_xp, ach_xp, ach_name):
    new_xp = before_xp + ach_xp
    print(new_xp)
    message = f"Achievement Unlocked: {ach_name}"
    return new_xp, message
