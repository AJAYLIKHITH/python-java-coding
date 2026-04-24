import java.util.Arrays;

public class petrol_vehicle {
    public static void main(String[] args) {
        int n=2;
        int size=5;
        int []v={1,2,3,4,5};
        int []p={1,0,1,0,1};
        for(int i=0;i<n;i++){
            for(int j=0;j<size;j++){
                if(p[j]==1){
                    v[j]*=2;
                }
            }
        }
        System.out.println(Arrays.toString(v));
    }
}
