import java.util.Scanner;

public class peak_customer_rating {
 public static void main(String[] args) {
    Scanner s=new Scanner(System.in);
    int n=s.nextInt();
    int [] arr=new int[n];
    for(int i=0;i<n;i++){
        arr[i]=s.nextInt();
    }
    int count=0;
    for(int i=1;i<n-1;i++){
        if(arr[i-1]<arr[i] && arr[i]>arr[i+1]){
            count++;
        }
    }
    System.out.println(count);
    s.close();

 }   
}
