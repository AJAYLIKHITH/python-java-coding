package java_practice;

import java.util.Scanner;

public class jagged_arrays {
    public static void main(String[] args) {
        Scanner s=new Scanner(System.in);
        int arr[][]=new int [3][];
        for(int i=0;i<arr.length;i++){
            System.out.println("enter the "+(i+1)+"th row size");
            int n=s.nextInt();
            arr[i]=new int[n];
            for(int j=0;j<n;j++){
                arr[i][j]=s.nextInt();
            }
        }

        for(int n[]:arr){
            for(int m:n){
                System.out.print(m+" ");
            }
            System.out.println();
        }
    }
}
