try:
    open("data.txt", "x").close()
except FileExistsError:
    pass  

f = open("data.txt", "w")
f.write("პირველი ხაზი მეორე ხაზი მესამე ხაზი")
f.close()

with open("data.txt", "r") as f:
    for line in f.readlines():
        print(line.strip())



"""1) შექმენით data.txt ფაილი პითონით, ამისთვის გამოიყენეთ ფაილზე "x"-ის უფლებით გახსნა (open ფუნქციას)

ფაილის შექმნის შემდეგ გასხსენით ფაილი სტანდარუტი გზით, ჩაწერეთ ინფორმაცია და დახურეთ. შემდეგ ფაილი გახსენით with open as სინტქასით და readlines() მეთოდის დახამრებთ ცალცალკე ხაზებზე გამოიტანეთ ფაილში ჩაწერილი ინფორმაცია"""