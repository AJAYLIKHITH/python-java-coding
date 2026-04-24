package java_practice;

class A{
    public A(){
        // super()
        System.out.println("in A");
    }

    public A(int x){
        // super()
        System.out.println("in A with x parameter");
    }

    public void display(){
        System.out.println("in A display");
    }

}

class B extends A{
    public B(){
        // super()
        System.out.println("in B");
        }

    public B(int x){
        // super()
        // idf we want with parameter then we need to specify manualy
        // super(x);
        this();
        System.out.println("in B with x parameter");
    }

    public void show(){
        System.out.println("in B show");
    }
}
public class inheritance {
    public static void main(String[] args) {
        B b=new B(4);
        b.display();
        // b.show();

    }
}
