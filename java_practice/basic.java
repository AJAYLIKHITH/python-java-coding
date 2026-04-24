package java_practice;

import java.util.Arrays;
import java.util.Scanner;

public class basic {
    int q=1;
    int w=1;
    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        basic b=new basic();
        Integer i=1;
        int arr[]=new int[10];
        System.out.println("enter the 10 numbers");
        for (int j=0;j<10;j++){
            arr[j]=s.nextInt();
        }
        int res[]=new int[2*arr.length];
        Arrays.sort(arr);
        System.out.println(Arrays.toString(arr));
        System.out.println(Integer.valueOf(b.q).equals(b.q));
        System.out.println(i.getClass().getName());
        System.out.println(b.q);
        System.out.println(((Object)b.q).getClass().getName());
    }
}
