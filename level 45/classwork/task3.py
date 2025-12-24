#indexError – არასწორ ინდექსზე წვდომა სიაში

#NameError – უცნობი ცვლადის გამოყენება

#SyntaxError – კოდის წერის წესების დარღვევა

#ZeroDivisionError – ნულზე გაყოფა

#Error – პროგრამა ჩერდება კონკრეტული ტექნიკური მიზეზით

#try – სცადე 

#else – შესრულდება თუ შეცდომა არ იყო

#finally – ყოველთვის სრულდება

try:
    a = int(input("რიცხვი: "))
    b = int(input("გამყოფი: "))
    print(a / b)
except ZeroDivisionError:
    print("ნულზე გაყოფა არ შეიძლება!")
except ValueError:
    print("შეიყვანე რიცხვი!")
else:
    print("ყველაფერი სწორად გაიყო!")
finally:
    print("დასრულდა.")
