import java.util.Scanner;

public class bmi_count_threshold {
    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        int n=s.nextInt();
        int []w=new int[n];
        int []h=new int[n];
        int count=0;
        int thres=s.nextInt();
        for(int i=0;i<n;i++){
            w[i]=s.nextInt();
        }
        for(int i=0;i<n;i++){
            h[i]=s.nextInt();
        }

        for(int j=0;j<n;j++){
            double cm=h[j]/100.0;
            double bmi=w[j]/(cm*cm);
            if (bmi<=thres) {
                count++;
            }
        }
        System.out.println(count);
        s.close();
    }
}
