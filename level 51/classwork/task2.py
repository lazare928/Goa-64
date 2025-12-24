def greet_people(special, *guests, **visitors):
    print(f" სტუმარი: {special} ")

    for guest in guests:
        print(f"მოგესალმები {guest}")

    for title, name in visitors.items():
        print(f" ბატონო/ქალბატონო {title} {name}")