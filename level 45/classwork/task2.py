
nums = [1,2,3,4,5,6,7,8,9]


doubles = [n*2 for n in nums if n%2]
print(doubles) 


plus5 = [n+5 for n in nums]
print(plus5)    


evens = [n for n in nums if not n%2]
print(evens) 
