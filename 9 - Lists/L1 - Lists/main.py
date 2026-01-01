# Lists (aka as Arrays in other languages) are ways to organise data
# Lists can store any data type strings, numbers, booleans also other Lists --> recurlists




def get_inventory():
    return ["Healing Potion", "Leather Scraps", "Iron Helmet", "Shortsword", 4.000, [12, 13, 13]]


# Don't edit below this line


def test():
    inventory = get_inventory()
    print(f"Inventory contains: {inventory}")
    print("=====================================")


def main():
    test()


main()
