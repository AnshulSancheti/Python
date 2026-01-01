# NOTE if any key is repeted across both the dictionaries then the final dictionary will only have the value from the second dictionary

def merge(dict1, dict2):
    new_dict = {}
    for key in dict1:
        new_dict[key] = dict1[key]
    
    for key in dict2:
        new_dict[key] = dict2[key]
    
    return new_dict
    
