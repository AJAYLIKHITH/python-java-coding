import java.util.HashSet;
import java.util.Scanner;

public class j2_str_substr_matching {
    public static void main(String[] args) {
        HashSet<String> unique=new HashSet<>();
        Scanner s=new Scanner(System.in);
        String str1=s.nextLine();
        String str2=s.nextLine();
        int k=s.nextInt();
        int count=0;
        for(int i=0;i<str1.length()-k+1;i++){
            for(int j=0;j<str2.length()-k+1;j++){
                if(!unique.contains(str1.substring(i, i+k)))
                if(str1.substring(i, i+k).equals(str2.substring(j,j+k))){
                        count++;
                        unique.add(str1.substring(i, i+k));
                }
            }
        }
        System.out.println(count);
        s.close();

    }
}
