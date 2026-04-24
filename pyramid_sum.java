import java.util.Scanner;

public class pyramid_sum {
    public static int sum(int n){
        if(n==1){
            return 1;
        }
        return (2*n)+sum(n-1);
    }
public static void main(String[] args) {
    Scanner s=new Scanner(System.in);
    int n=s.nextInt();
    int Sum=0;
    for(int i=n;i>0;i--){
        Sum+=sum(i);
    }
    System.out.println(Sum);
    s.close();
}
}