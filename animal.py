class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def say(self):
        print(self.name, 'says: ...')