word = input("შეიყვანე სიტყვა: ")

position = word.find('a')  

if position != -1:
    print(f"ასო 'a' სიტყვაში პირველად არის : {position}")
else:
    print("ასო 'a' სიტყვაში არ არის.")
