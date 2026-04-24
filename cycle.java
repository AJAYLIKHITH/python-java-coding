public class cycle implements bicycle{
public void applybreak(int i){
    for(int k=0;k<i;k++)
        System.out.println("break");
}
public void applyacc(int j){
    for(int k=0;k<j;k++)
        System.out.println("acc");
}
public static void main(String[] args) {
    bicycle b=new cycle();
    b.applyacc(2);
    b.applybreak(3);
    char ch[]={'a','b','c'};
    String s=new String(ch);
    System.out.println(s);
    
}
}
