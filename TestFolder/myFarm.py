import random

from idna import check_initial_combiner


class Pet:  #消耗:走路&撒嬌, 回覆:吃&睡覺
    def __init__(self, name, Fullness, energy):
        self.name = name
        self.Fullness = Fullness
        self.energy = energy
    def __str__(self):
        return f"{self.name}, Fullness:{self.Fullness}, Energy: {self.energy}"
    def Speak(self):
        return f"{self.name} says : {self.__class__.sound}"
    def Sleep(self,time):
        self.energy += time
        if self.energy > 100:
            self.energy = 100
    def Walk(self,distance):
        self.Fullness -= distance
    def Eat(self,amount):
        self.Fullness += amount
        if self.Fullness > 100:
            self.Fullness = 100
    def Cuddle(self,time):
        self.energy -= time
        if self.energy > 100:
            self.energy = 100
    def Touch(self): #隨機感到開心跟生氣
        x = random.random()*10
        if x > 4:
            return f"When you touch {self.name}, it is happy and says : {self.__class__.sound}"
        else:
            return f"When you touch {self.name}, it is angry and just {self.__class__.reaction_bad}"

class Livestock: #消耗:走路, 回覆:吃&睡覺
    def __init__(self, name, Fullness, energy):
        self.name = name
        self.Fullness = Fullness
        self.energy = energy
    def __str__(self):
        return f"{self.name}, Fullness:{self.Fullness}, Energy: {self.energy}"
    def Speak(self):
        return f"{self.name} says : {self.__class__.sound}"
    def Touch(self):
        x = random.random()*10
        if x > 4:
            return f"When you touch {self.name}, it is happy and says : {self.__class__.sound}"
        else:
            return f"When you touch {self.name}, it is angry and just {self.__class__.reaction_bad}"
    def Sleep(self,time):
        self.energy += time
        if self.energy > 100:
            self.energy = 100
    def Walk(self,distance):
        self.Fullness -= distance
    def Eat(self,amount):
        self.Fullness += amount
        if self.Fullness > 100:
            self.Fullness = 100

class Poultry: #消耗:走路  回覆:吃&睡覺
    def __init__(self, name, Fullness, energy):
        self.name = name
        self.Fullness = Fullness
        self.energy = energy
    def __str__(self):
        return f"{self.name}, Fullness:{self.Fullness}, Energy: {self.energy}"
    def Speak(self):
        return f"{self.name} says : {self.__class__.sound}"
    def Touch(self):
        x = random.random()*10
        if x > 4:
            return f"When you touch {self.name}, it is happy and says : {self.__class__.sound}"
        else:
            return f"When you touch {self.name}, it is angry and just {self.__class__.reaction_bad}"
    def Sleep(self,time):
        self.energy += time
        if self.energy > 100:
            self.energy = 100
    def Walk(self,distance):
        self.Fullness -= distance
    def Eat(self,amount):
        self.Fullness += amount
        if self.Fullness > 100:
            self.Fullness = 100

class Cat(Pet):
    sound = "Meow~"
    reaction_bad = "jump away"
class Cow(Livestock):
    sound = "Moooooo-"
    reaction_bad = "Grunt loudly."
class Pig(Livestock):
    sound = "krrrr"
    reaction_bad = "Try to bite you"
class Horse(Livestock):
    sound = "shi--yi---"
    reaction_bad = "snort loudly and try to bite you"
class Chicken(Poultry):
    sound = "ku-ku-ku-"
    reaction_bad = "Flap its wings loudly"

#Default Value
Orange8 = Cat("Orange8",60,60 )
Benz = Cat("Benz",60,60 )
KFC = Chicken("KFC", 60,60)
TKK = Chicken("TKK", 60,60)
Chihiro_no_haha = Pig("Chihiro_no_haha",60,60)
Chihiro_no_chichi = Pig("Chihiro_no_chichi",60,60)
Kobe_Wagyu = Cow("Kobe_Wagyu", 60,60)
USDA_Prime = Cow("USDA_Prime", 60,60)
Ma_yoyo = Horse("Ma_yoyo", 60,60)
Ma_ying_jiu = Horse("Ma_ying_jiu", 60,60)
#Default Value
print("Default:", Orange8, Benz ,KFC, TKK)
#Morning Movement
Orange8.Walk(10)
Benz.Walk(0)
KFC.Walk(20)
TKK.Walk(5)
Chihiro_no_haha.Walk(3)
Chihiro_no_chichi.Walk(4)
Kobe_Wagyu.Walk(40)
USDA_Prime.Walk(20)
Ma_yoyo.Walk(50)
Ma_ying_jiu.Walk(60)
#

#Lunch Feed
Orange8.Eat(10)
Benz.Eat(20)
KFC.Eat(30)
TKK.Eat(10)
Chihiro_no_haha.Eat(20)
Chihiro_no_chichi.Eat(15)
Kobe_Wagyu.Eat(60)
USDA_Prime.Eat(50)
Ma_yoyo.Eat(40)
Ma_ying_jiu.Eat(20)
#

#Evening back to Farm

#

#Night Feed
Orange8.Eat(5)
Benz.Eat(10)
KFC.Eat(15)
TKK.Eat(5)
Chihiro_no_haha.Eat(10)
Chihiro_no_chichi.Eat(8)
Kobe_Wagyu.Eat(30)
USDA_Prime.Eat(20)
Ma_yoyo.Eat(30)
Ma_ying_jiu.Eat(10)
#

#Night Sleep
Orange8.Sleep(50)
Benz.Sleep(50)
KFC.Sleep(50)
TKK.Sleep(50)
Chihiro_no_haha.Sleep(50)
Chihiro_no_chichi.Sleep(50)
Kobe_Wagyu.Sleep(50)
USDA_Prime.Sleep(50)
Ma_yoyo.Sleep(50)
Ma_ying_jiu.Sleep(50)
#

#Day-end Value
Orange8_Day_end = Orange8.__str__()
Benz_Day_end = Benz.__str__()
KFC_Day_end = KFC.__str__()
TKK_Day_end = TKK.__str__()
Chihiro_no_haha_Day_end = Chihiro_no_haha.__str__()
Chihiro_no_chichi_Day_end = Chihiro_no_chichi.__str__()
Kobe_Wagyu_Day_end = Kobe_Wagyu.__str__()
USDA_Prime_Day_end = USDA_Prime.__str__()
Ma_yoyo_Day_end = Ma_yoyo.__str__()
Ma_ying_jiu_Day_end = Ma_ying_jiu.__str__()
#


print(Orange8_Day_end)
# print(Day_end_Benz)
# print(Day_end_KFC)
# print(Day_end_TKK)
# print(Day_end_Chihiro_no_haha)
# print(Day_end_Chihiro_no_chichi)
# print(Day_end_Kobe_Wagyu)
# print(Day_end_USDA_Prime)
# print(Day_end_Ma_ying_jiu)
# print(Day_end_Ma_yoyo)

# print(Ma_ying_jiu.Touch())
# print(USDA_Prime.Touch())
# print(Chihiro_no_chichi.Touch())
# print(KFC.__str__())
# print(KFC.Speak())
# print(Chihiro_no_haha.__str__())
# print(Chihiro_no_haha.Speak())
# print(Ma_yoyo.__str__())
# print(Ma_yoyo.Speak())
# print(Kobe_Wagyu.__str__())
# print(Kobe_Wagyu.Speak())
# print(USDA_Prime.Speak())