import java.util.Arrays;
import java.util.Scanner;

public class J1st_half_2nd_half_reverse {
    public static String reverse(int arr[],int n){
            int i=0,j=n-1;
            while(i<j){
                int temp=arr[i];
                arr[i]=arr[j];
                arr[j]=temp;
                i++;j--;
            }
            return Arrays.toString(arr);
    }
    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        int n=s.nextInt();
        int [] arr=new int[n];
        for(int i=0;i<n;i++){
            arr[i]=s.nextInt();
        }
        int mid=n/2,left=0,right=0;
        for(int i=0;i<mid;i++){
            left+=arr[i];
        }
        for(int i=mid;i<n;i++){
            right+=arr[i];
        }
        if(left<right){
            System.out.println(reverse(arr, n));
        }
        else{
            System.out.println(Arrays.toString(arr));
        }
        s.close();

    }
}
