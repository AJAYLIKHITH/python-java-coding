import java.util.HashMap;

public class first_occurance_char_in_str {
    public static String repeate(String str){
        HashMap<Character,Integer> hs=new HashMap<>();
        StringBuilder sb=new StringBuilder();
        int n=str.length();
        for(int i=0;i<n;i++){
            char ch=str.charAt(i);

            hs.putIfAbsent(ch, i+1);

            int rep=hs.get(ch);

            for (int j=0;j<rep;j++){
                sb.append(ch);
            }
            if (i<n-1){
            sb.append('-');
            }
        }
        return sb.toString();
    }
    public static void main(String[] args) {
        String input = "abcaba";
        String output = repeate(input);
        System.out.println(output);
    }

}