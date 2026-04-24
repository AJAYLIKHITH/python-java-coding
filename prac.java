public class prac {
    static void mul(int n){
        for(int i=1;i<=10;i++){
            System.out.println(n+"*"+i+"="+n*i);
        }
    }static void st(int n){
        for(int i=n;i>0;i--){
            for(int j=i;j>0;j--){
            System.out.print("*");
        }
        System.out.println();
    }
    }
    static int sum(int n){
        if(n==1){
            return 1;
        }
        else{
            return n+sum(n-1);
        }
    }
    static int avg(int ...arr){
        int res=0;
        int count=0;
        for(int i:arr){
             res=res+i;
             count++;
        }
        int avg=res/count;
        return avg;
    }
    public static void main(String[] args) {
        mul(3);
        st(4);
        System.out.println(sum(4));
        System.out.println(avg(2,3,5));
    }
}