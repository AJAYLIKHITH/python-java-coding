import java.util.Arrays;
// import java.util.Stack;

public class valid_anagram {
    public static boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) {
            return false;
        }
        char[] sSort = s.toCharArray();
        char[] tSort = t.toCharArray();
        Arrays.sort(sSort);
        Arrays.sort(tSort);
        return Arrays.equals(sSort, tSort);
    }
    public static void main(String[] args) {
        String s1="abap";
        String s2="baaap";
        if(isAnagram(s1,s2)){
            System.out.println("anagram");
        }
        else{
            System.out.println("not anagram");
        }
    }
}