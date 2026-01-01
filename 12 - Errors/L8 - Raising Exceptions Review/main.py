try:
    raise ZeroDivisionError("zero division")
except Exception as e:
    print("zero")


# prints zero

try:
    raise Exception("zero division")
except ZeroDivisionError as e:
    print("zero")

# Gives an error



# Because an except block can only catch either the exception or a subclass as 
# ZeroDivisionError is a subclass of Exception it can be caugth by the Excpet block in the first case but not in the second case 

try:
    raise Exception("zero division")
except ZeroDivisionError as e:
    print("zero")
except Exception as e:
    print("other")

# Here other gets printed because the first except block is looking for specifically the ZeroDivisionError 