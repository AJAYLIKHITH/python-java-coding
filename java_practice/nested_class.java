package java_practice;

interface inter{
    void show();
}

class Outer implements inter{

    @Override
    public void show() {
        System.out.println("In outer class");
    }

    // Method Overloading
    public void show(int a) {
        System.out.println("Outer class with int a: " + a);
    }

    // Inner class
    class Inner {
        public void show1() {
            System.out.println("In inner class");
        }
    }
}

public class nested_class {
    public static void main(String[] args) {

        Outer o = new Outer();
        o.show();
        o.show(10);

        // Creating inner class object
        Outer.Inner i = o.new Inner();
        i.show1();
    }
}
