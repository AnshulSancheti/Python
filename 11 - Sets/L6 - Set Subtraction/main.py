# If you subtract sets then all the resultant set will have only the elements in set 1 that are not there in set 2
# res = set1 - set2




def find_missing_ids(first_ids, second_ids):

    set1 = set()
    set2 = set()

    for id in first_ids:
        set1.add(id)
    for id in second_ids:
        set2.add(id)

        
    return set1 - set2

    # returns everything in set1 that does not exist in set2 
    # removes set2 from set1
