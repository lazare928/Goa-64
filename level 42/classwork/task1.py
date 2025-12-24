

numbers = {1, 2, 3, 4, 5}



numbers.add(7)
numbers.add(8)


numbers.remove(2)
numbers.remove(3)

print("განახლებული set:", numbers)


other_numbers = {5, 6, 7, 8, 9}


union_set = numbers.union(other_numbers)           
intersection_set = numbers.intersection(other_numbers)  
difference_set = numbers.difference(other_numbers)     


print("Union:", union_set)
print("Intersection:", intersection_set)
print("Difference:", difference_set)
