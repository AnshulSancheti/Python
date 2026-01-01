names_dict = {
    "jack": "bronson",
    "jill": "mcarty",
    "joe": "denver"
}

del names_dict["joe"]

print(names_dict)
# Prints: {'jack': 'bronson', 'jill': 'mcarty'}


# You can delete any key using the del keyword

del names_dict["unknown"]
# ERROR cant delete a key that does not exist