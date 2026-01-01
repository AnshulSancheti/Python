# don't do this
def craft_sword(metal_bar):
    
        if metal_bar == "bronze":
            print( "bronze sword")
        elif metal_bar == "iron":
            print( "iron sword")
        elif metal_bar == "steel":
            print( "steel sword")
        else:
            raise Exception("invalid metal bar")
    



try:
     craft_sword("diamond")
except Exception as e:
        print(f"An error occurred: {e}")