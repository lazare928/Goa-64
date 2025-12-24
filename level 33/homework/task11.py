def longest_word(words):
    if not words:
        return None 

    max_word = words[0]
    
    for word in words:
        if len(word) > len(max_word):
            max_word = word 

    return max_word

words_list = ["apple", "banana", "strawberry", "orange"]
print(longest_word(words_list)) 
