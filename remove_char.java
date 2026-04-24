import java.util.HashSet;

public class remove_char {
    static String removeChars(String str1, String str2) {
        StringBuilder sb=new StringBuilder();
        HashSet<Character> hs=new HashSet<>();
        for(char ch:str2.toCharArray()){
            hs.add(ch);
        }
        for(char ch:str1.toCharArray()){
            if(!hs.contains(ch)){
                sb.append(ch);
            }
        }
        return sb.toString();
    }
    public static void main(String[] args) {
        
    }
}
