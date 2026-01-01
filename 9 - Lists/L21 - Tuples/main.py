# Tuples are collections of data that are ordered and unchangeable. 
# You can think of a tuple as a List with a fixed size. Tuples are created with round brackets:

# tuples can somewhat be used as objects with no key (or key as array indexes) and values

def get_heroes():
    heroes = [
        (
            "Glorfindel",
            2093,
            True,
        ),
        (
            "Gandalf",
            1054,
            False,
        ),
        (
            "Gimli",
            389,
            False,
        ),
        (
        "Aragorn",
        87,
        False,
        )
    
    ]
    tuple_as_object(heroes)

    return heroes


# This is how we can access elements from a tuple

my_tuples = [
    ("this is the first tuple in the list", 45, True),
    ("this is the second tuple in the list", 21, False)
]
print(my_tuples[0][0]) # this is the first tuple in the list
print(my_tuples[0][1]) # 45
print(my_tuples[1][0]) # this is the second tuple in the list
print(my_tuples[1][2]) # False


# Tuple unpacking 

dog = ("Fido", 4)
dog_name, dog_age = dog
print(dog_name)
# Fido
print(dog_age)
# 4

# With unpacking a tuple can almost perfectly resemble an object but only in the context of that array

def tuple_as_object (champions):
    for champion in champions:
        champion_name = champion[0]
        champion_age = champion[1]
        is_elf = champion[2]

        print(
            f"{champion_name} is {champion_age} years old and elf {is_elf}"
        )