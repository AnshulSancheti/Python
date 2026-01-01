# Bitwise And Operator - &.
# This is the same as performing a bundle of And operations on each bit of a Number
# 0b0101 & 0b0111 = 5 & 7 = 5
# Bitwise & only returns the number of 1's in the input




can_create_guild = 0b1000
can_review_guild = 0b0100
can_delete_guild = 0b0010
can_edit_guild = 0b0001


def get_create_bits(user_permissions):
    return user_permissions & can_create_guild


def get_review_bits(user_permissions):
    return user_permissions & can_review_guild



def get_delete_bits(user_permissions):
    return user_permissions & can_delete_guild



def get_edit_bits(user_permissions):
    return user_permissions & can_edit_guild


# Bitwise OR

def calculate_guild_perms(glorfindel, galadriel, elendil, elrond):
    return glorfindel | galadriel | elendil | elrond

