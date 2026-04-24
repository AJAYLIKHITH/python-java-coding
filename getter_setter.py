class A:
    def __init__(self):
        self.a = 0
        self.b = 0
        self.res = 0

    def __add(self):  # private method
        self.res = self.a + self.b
        return self.res
    @property
    def get_result(self):
        # Access private method within the class
        self.__add()
        return self.res

    @property
    def values(self):
        return self.a, self.b

    @values.setter
    def set(self, tup):
        self.a, self.b = tup

class B(A):
    def show(self):
        print(super()._A__add()) #name mangling
        self.set = (4, 5)         # Using setter to set a and b
        print("a and b:", self.values)
        print("Sum (via private __add):", self.get_result)  # Accessing result via getter


# Run the test
obj = B()
obj.show()
