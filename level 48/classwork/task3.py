
numbers = [1, 2, 3, 4, 5, 6, 7, 8, ]

squares = list(map(lambda x: x**2, numbers))

even = list(filter(lambda x: x % 2 == 0, numbers))

print("საწყისი სია:", numbers)
print("მეორე ხარისხში აყვანილი:", squares)
print("ლუწი რიცხვები:", even)
