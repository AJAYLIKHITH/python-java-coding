import java.util.ArrayList;
import java.util.Arrays;
// import java.util.HashSet;
import java.util.Scanner;

public class rotate_array {

    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        int n=s.nextInt();
        int d=s.nextInt();
        int arr[]=new int[n];
        for(int i=0;i<n;i++){
            arr[i]=s.nextInt();
        }
        ArrayList<Integer> al=new ArrayList<>();
        for(int i=0;i<arr.length;i++){
            al.add(arr[i]);
        }
        System.out.println(al.toString());
        for(int i=0;i<d;i++){
            int rem=al.remove(0);
            al.add(rem);
        }
        for(int i=0;i<al.size();i++){
            arr[i]=al.get(i);
        }
        System.out.println(Arrays.toString(arr));
        s.close();

    }
}