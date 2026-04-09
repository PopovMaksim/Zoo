from animal import Animal

class Cat(Animal):
    def __init__(self, name, age, jump_height):
        super().__init__(name, age)
        self.jump_height = jump_height
    def say(self):
        print(self.name, "says: Meow!")