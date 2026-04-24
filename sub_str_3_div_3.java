import java.util.Scanner;

public class sub_str_3_div_3 {
    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        String str=s.nextLine();
        int count=0;
        for(int i=0;i<str.length()-2;i++){
            int sum=0;
            for(int j=i;j<i+3;j++){
                
                sum+=Character.getNumericValue(str.charAt(j));
            }
            if(sum%3==0){
                count++;
            }
        }
        System.out.println(count);
        s.close();

    }
}
