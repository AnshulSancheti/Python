# Dictionaries in Python are used to store data values in key -> value pairs. 
# Dictionaries are a great way to store groups of information.




def get_character_record(name, server, level, rank):
    return {
        "name" : name,
        "server" : server,
        "level" : level,
        "rank" : rank,
        "id" : f"{name}#{server}"
    }
