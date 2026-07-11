class MyClass:
    __privateVar = 27

    def privateMethod(self):
        print("I'm inside class Myclass")

    def hello(self):
        print("Private variable class", self.__privateVar)

foo = MyClass() 
foo.hello()
foo.privateMethod()