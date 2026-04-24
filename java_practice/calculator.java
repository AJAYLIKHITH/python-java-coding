package java_practice;

import java.util.Scanner;

public class calculator {
    public int add(int a,int b){
        return a+b;
    }

    public int subtract(int a,int b){
        return a-b;
    }

    public double  divide(double a,double b){
        return a/b;
    }

    public int multi(int a,int b){
        return a*b;
    }
}

class demp{
    public static void main(String[] args) {
        int a,b;
        Scanner s=new Scanner(System.in);
        System.out.println("enter the a value");
        a=s.nextInt();
        System.out.println("enter the b value");
        b=s.nextInt();

        int ch;
        while(true){
        System.out.println("enter the your choice 1.add 2.sub 3.multi 4.divide 5.exit");
        ch=s.nextInt();

        calculator c=new calculator();
        if(ch==5){
            break;
        }
        switch (ch) {
            case 1:
                System.out.println(c.add(a, b));
                break;
            case 2:
                System.out.println(c.subtract(a, b));
                break;
            case 3:
                System.out.println(c.multi(a, b));
                break;
            case 4:
                System.out.println(c.divide((double)a, (double)b));
                break;
            default:
                throw new AssertionError();
        }
        }
    }
}
