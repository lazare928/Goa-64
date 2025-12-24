
sentence = "Hello world"
words = sentence.split()  
print(words)  


nums = "1 2 3 4 5 6"
nums = nums.split("-")  
print(nums) 
nums = nums [::-1]



words = ['Hello', 'Bye']
sentence = ' '.join(words) 
print(sentence)  


date = ['2025', '06', '29']
date_string = '-'.join(date)
print(date_string) 




text = "I love Java"
new_text = text.replace("Java", "Python")
print(new_text) 


text = "1,2,3,4"
new_text = text.replace(",", ";")
print(new_text)  




text = "   hello world              "
clean_text = text.strip()
print(clean_text)  


