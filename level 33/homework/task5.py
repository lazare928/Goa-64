def compute_average(lst):
    if not lst:
        return 0  
    total = 0
    for num in lst:
        total += num
    return total / len(lst)

numbers = [10, 20, 30]
print(compute_average(numbers))  
