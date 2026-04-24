package java_practice;

public class AnoRef {
    public AnoRef(){
        System.out.println("in AnoRef ");
    }
    public void show(){
        System.out.println("in show method");
    }
    public static void main(String[] args) {
        AnoRef a=new AnoRef(); //referenced obj
        new AnoRef();  //anonymous obj
    }
}
