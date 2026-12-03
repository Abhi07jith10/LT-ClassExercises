#create a class named employee and
#method1 >>> basic with values ,name and salary
# method2 >>>> calculate the HRA >> 20%of basic salary
# method3 >>>> display name,basic salary,HRA

class employee():
    def details(self,name,salary):
        self.name=name
        self.salary=salary
        print(f"Hy {name}")

    def HRA(self):
        hra=self.salary*20/100
        hra=self.HRA
        print(hra)

    def display(self):
        hra=self.salary*20/100
        print(f"Hy your name is {self.name} salary is {self.salary} and HRA is {hra}")

obj1=employee()
obj1.details(name="Abhi",salary=10000)
obj1.HRA()
obj1.display()

