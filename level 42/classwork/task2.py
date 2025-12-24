# Dictionary არის მონაცემთა ტიპი, რომელიც ინახავს key-value წყვილებს

# შევქმნათ dictionary სახელად person
person = {
    "name": "lazare",
    "hobby": "reading",
    "height": 165,
    "weight": 55
}


copy_person = person.copy()


print(person.get("name"))


print(person.items())


print(person.keys())


print(person.values())


person.pop("hobby")


person.popitem()


person.update({"age": 27})


person.clear()
