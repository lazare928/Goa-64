
text = "This is a sample string for searching."

search_word = input("შეიყვანე სიტყვა: ")

position = text.find(search_word)

if position != -1:
    print(f"სიტყვა მოიძებნა პოზიციაზე: {position}")
else:
    print("word not found")

