class IOString:
    def __init__(self):
        self.str1=""
    def get_String(self):
        self.str1=input("Enter String: ")
    def print_String(self):
        print("Result is : ", self.str1.upper())
str1=IOString()
str1.get_String()
str1.print_String()

class fruit:
    def __init__(self, name, color):
        self.name=name
        self.color=color
    def intro(self):
        print("Hello I am", self.name)
apple=fruit('Apple', 'Red')
apple.intro()