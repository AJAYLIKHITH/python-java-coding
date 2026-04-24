import java.util.Scanner;

public class adj_array_div_by_k {
    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        int n=s.nextInt();
        int arr[]=new int[n];
        for(int i=0;i<n;i++){
            arr[i]=s.nextInt();
        }
        int x=s.nextInt();
        int sum=0;
        if((arr[0]+arr[n-1])%x==0){
            sum+=(arr[0]+arr[n-1]);
        }
        for(int i=0;i<n-1;i++){
            if((arr[i]+arr[i+1])%x==0){
                sum+=(arr[i]+arr[i+1]);
            }
        }
        System.out.println(sum);
        s.close();
    }
}
