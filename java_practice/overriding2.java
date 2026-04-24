package java_practice;

public class overriding2 extends overriding {
    public String ring(int time){
        if(time>20){
            return "dong dong";
         }
        else{
            return super.ring(time);
        }
    }
}
class main2{
    public static void main(String[] args) {
        overriding2 o2=new overriding2();
        System.out.println(o2.ring(10));
        System.out.println(o2.ring(25));
    }
}
