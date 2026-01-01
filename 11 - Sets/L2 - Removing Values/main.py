# You can remove a value from a set by using the .remove() function

fruits = {"apple", "banana", "grape"}
fruits.remove("apple")
print(fruits)
# Prints: {'banana', 'grape'}

# NOTE you will get an error if you try to remove a value from a set that does not exist.

my_val = {}
print(type(my_val))