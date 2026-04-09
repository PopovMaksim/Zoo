from animal import Animal

class Lizard(Animal):
    def __init__(self, name, age, tongue_lenght):
        super().__init__(name, age)
        self.tongue_lenght = tongue_lenght