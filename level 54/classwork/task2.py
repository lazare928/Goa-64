"""2) შექმენით Fighter კლასი და გაუწერეთ მინიმუმ 3 ატრიბუტი, შემდეგ შექმნით ამ კლასის 3 ინსტანცია და დაბეჭდეთ ერთ-ერთის თვისებები. დაწერეთ ობიექტზე ორინეტირებული პროგრამირება"""

class Fighter:
    def __init__(self, name, health, power):
        self.name = name        
        self.health = health    
        self.power = power      

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Health: {self.health}")
        print(f"Power: {self.power}")

fighter1 = Fighter("Queen", 120, 20)
fighter2 = Fighter("King", 180, 18)
fighter3 = Fighter("Prince", 100, 25)

