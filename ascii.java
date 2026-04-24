import java.util.*;;
public class ascii {
    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        int asci[]=new int[4];
        char st[]=new char[4];
        for(int i=0;i<4;i++){
            asci[i]=s.nextInt();
        }
        for(int i=0;i<4;i++){
         st[i]=(char)asci[i];
        }
        System.out.println(Arrays.toString(st));
        s.close();
    }
}
