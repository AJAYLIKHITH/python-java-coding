import java.util.Scanner;

public class lucky_number {
    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        String str=s.nextLine();
        int sum=0;
        str=str.toUpperCase();
        for(int i=0;i<str.length();i++){
            if((i+1)%2!=0 || ((int)str.charAt(i))%2!=0){
                sum+=(i+1)*(int)str.charAt(i);
            }
        }
        System.out.println(sum);
        s.close();
        
    }
}
