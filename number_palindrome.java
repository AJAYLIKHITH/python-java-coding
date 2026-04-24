import java.util.Scanner;
public class number_palindrome {
    public static boolean is_pal(int num){
    // int ogs=num;
    // StringBuilder rev=new StringBuilder();
    // int last=0;
    // while(num!=0){
    //     last=num%10;
    //     rev.append(last);
    //     num=num/10;
    // }
    // String s=new String(rev);
    // if(ogs==Integer.parseInt(s)){
    //     return true;
    // }
    // return false;
    StringBuilder sb=new StringBuilder(Integer.toString(num));
    StringBuilder rev=sb.reverse();
    if(sb.equals(rev)){
        return true;
    }
    return false;
}
    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        int num=s.nextInt();
        if(num<0){
            System.out.println("invalid");
        }
        boolean check=is_pal(num);
        if(check){
            System.out.println(num+" is a plindrome");
        }
        else{
            System.out.println(num+" is not a palindrome");
        }
        s.close();
    }
}
