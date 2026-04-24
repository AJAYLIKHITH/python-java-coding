import java.util.*;
class Solution {
    public boolean isSubset(int a[], int b[]) {
        HashMap<Integer, Integer> hp = new HashMap<>();

        // Build frequency map of array a
        for (int ele : a) {
            hp.put(ele, hp.getOrDefault(ele, 0) + 1);
        }
        // Check if all elements of b exist in a
        for (int ele : b) {
            if (!hp.containsKey(ele) || hp.get(ele) == 0) {
                return false; // element not found or exhausted
            }
            hp.replace(ele, hp.get(ele) - 1);
        }

        return true;
    }
}

