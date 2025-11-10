class Person:
    def __init__(self, name, age,address, gender,height):
        self.name = name
        self.age = age
        self.__height = "6 feet"
        self.address = address
        self.gender = gender

    def printPerson(self):
        print(self.name)
        print(self.age)
        print(self.__height)
        print(self.address)
        print(self.gender)

