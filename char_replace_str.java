import java.util.Scanner;
// import java.math.*;
public class char_replace_str {
    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        String st=s.nextLine();
        st=st.toLowerCase();
        StringBuilder sb=new StringBuilder(st);
        char ch[]=st.toCharArray();
        for(int i=0;i<st.length();i++){
            double pos=Math.sqrt(((int)ch[i]-97)+1);
            if (pos == (int) pos && ch[i] != 'a' && ((i > 0 && pos != (ch[i - 1] - 'a') + 1) || (i < ch.length - 1 && pos != (ch[i + 1] - 'a') + 1))) {
                    sb.setCharAt(i, ((char)(pos+96)));
            }
        }
        System.out.println(sb.toString());
        s.close();
    }
}
