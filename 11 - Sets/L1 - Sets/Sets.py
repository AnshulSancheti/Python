# Sets are like lists but they gaurentee uniqueness i.e. there can only be one of each element in a set

fruits = {"apple", "banana", "grape"}
print(type(fruits))
# Prints: <class 'set'>

print(fruits)
# Prints: {'banana', 'grape', 'apple'}


#--------------------------------------------------------------------------------------------------------------------------------------------------

# Adding Values
# You can add an element in the set with .add() method

fruits = {"apple", "banana", "grape"}
fruits.add("pear")
print(fruits)
# Prints: {'pear', 'banana', 'grape', 'apple'}

# NOTE if you add a value that is already within the set it does not throw an error - nothing happens and the set does not get changed


#----------------------------------------------------------------------------------------------------------------------------------------------------

# Set Iteration
# Sets can be iterated like any normal iterable. But since sets are unordered the order in which they get iterated is random

fruits = {"apple", "banana", "grape"}
for fruit in fruits:
    print(fruit)
    
    # Prints:   
    # banana    # apple     #grape
    # grape     # grape     #apple
    # apple     # banana    #banana
    # Anything is possible
