// import java.util.*;

public class step_array {
    
    public static int minStepsToLast(int[] arr) {
        int n = arr.length;
        int index = 0;
        int steps = 0;
        
        // To detect infinite loops
        boolean[] visited = new boolean[n];

        while (index >= 0 && index < n) {
            if (index == n - 1) {
                return steps; // reached last index
            }

            if (visited[index]) {
                return -1; // loop detected
            }

            visited[index] = true;
            index = index + arr[index]; // move forward/backward
            steps++;
        }

        // If went out of bounds
        return -1;
    }

    public static void main(String[] args) {
        int[] arr1 = {1, 2, -1, 2};
        System.out.println(minStepsToLast(arr1)); // Output: 2

        int[] arr2 = {2, 3, -1, 2, 4, -2};
        System.out.println(minStepsToLast(arr2)); // Output: -1
    }
}
