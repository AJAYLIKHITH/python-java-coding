class A:
    def call(self):
        print("hello")
        
class B(A):
    def call(self):
        print("hii")

class C(A):
    def call(self):
        print("bye..")

class D(B,C):
        pass
o=D()
o.call()