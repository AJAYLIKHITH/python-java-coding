def greet(fx):
    def mfx(*args, **kwargs):
        print("addition")
        fx(*args,**kwargs)
        
       
    return mfx
@greet
def hello(a,b):
    print(a+b)
    
hello(2,3)