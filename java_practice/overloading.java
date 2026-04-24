package java_practice;

public class overloading {
    public int add(int a,int b){
        return a+b;
    }
    public int add(int a,int b,int c){
        return a+b+c;
    }
}
class main1{
    public static void main(String[] args) {
        overloading o=new overloading();
        System.out.println(o.add(1,2));
        System.out.println(o.add(1, 2,3));

    }
}
