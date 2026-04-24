package java_practice;

public class static_method {
    static{
        System.out.println("static block called");
        
    }
    static String name="ajaj";
    int no=2;
    char symbol='A';
    public static void display(){
        System.out.println("it is static method and access the variable "+name);
    }

    public static void display_instance(static_method s){
    System.out.println("it is also static method but can access instance varialbles "+s.no+" and "+s.symbol);
    }
    public static void main(String[] args) {
        static_method.display();
        static_method s=new static_method();
        s.no=10;
        s.symbol='B';
        static_method.display_instance(s);
    }
}
