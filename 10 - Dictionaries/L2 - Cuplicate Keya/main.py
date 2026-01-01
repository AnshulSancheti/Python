# Duplicate keys do not exist in a dictionary, 
# if at all someone entered a duplicate key the value will just get overwritten and the key will take on the latest value




def get_character_record(name, server, level, rank):
    return {
        "name": name,
        "server": server,
        "level": level,
        "rank": rank,
    }
