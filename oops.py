class Student:
    def set_data(self, name, age):
        self.name = name
        self.age = age

s1 = Student()
s1.set_data("Abhi", 22)    # you must call it yourself

print(s1.name)    # Abhi
print(s1.age)     # 22