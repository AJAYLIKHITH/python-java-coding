import java.util.Scanner;

public class max_level {
public static void main(String[] args) {
    Scanner s=new Scanner(System.in);
    int init_energy=s.nextInt();
    StringBuilder sb=new StringBuilder();
    while (init_energy>0) {
        int power=1;
        while(power*2<=init_energy){
            power*=2;
        }
        sb.append(power);
        init_energy-=power;
    }
    System.out.println(sb.toString());
    s.close();
}
}