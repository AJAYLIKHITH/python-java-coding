// import java.util.ArrayList;
import java.util.Arrays;
// import java.util.HashSet;
// import java.util.List;
import java.util.Scanner;

public class valid_permutations {
    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        int n=s.nextInt();
        int[] arr=new int[n];
        for(int i=0;i<n;i++){
            arr[i]=s.nextInt();
        }
        Arrays.sort(arr);
        // HashSet<Integer> set=new HashSet<>();
        // for(int i=0;i<n;i++){
        //     set.add(arr[i]);
        // }

        // ArrayList<Integer> l=new ArrayList<>(); 
        //     for(int i=1;i<=n;i++){
        //         if(!set.contains(i)){
        //             l.add(i);
        //         }
        //     }
        // int idx = 0;
        // int operations = 0;
        // for (int i = 1; i < n && idx < l.size(); i++) {
        //     if (arr[i] == arr[i - 1]) {
        //         int target = l.get(idx++);
        //         operations += (target - arr[i]);
        //         arr[i] = target; // replace duplicate with missing number
        //     }
        // }
        int operations=0;
        for(int i=0;i<n;i++){
            if(arr[i]<i+1){
                operations+=(i+1-arr[i]);
            }
            arr[i]=i+1;
        }
        System.out.println(operations);
        s.close();
        }
    }

