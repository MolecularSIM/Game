
class Citizen:
    def __init__(self, age, position):
        self.age = age
        self.position = position  # Default position
    def get_info(self):
        return f"Name: {self.name}, Age: {self.age}, Position: {self.position}"
    