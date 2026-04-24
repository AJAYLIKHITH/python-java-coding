import java.util.Random;
import java.util.Scanner;
public class game {
    int b,n;
    int no_of_guesses;
    Scanner x=new Scanner(System.in);
    game(){
        Random r=new Random();
        b=r.nextInt(100);
    }
    public void take(){
        System.out.println("enter the no");
        n=x.nextInt();
    }
    public boolean guesses(){
        no_of_guesses++;
        if (b==n) {
            System.out.println("you win.. and no of guesses is "+no_of_guesses);
            return true;
        }
        else if(n>b){
            System.out.println("too high");
        }
        else if(n<b){
            System.out.println("too low");
        }
        return false;
    }
    public static void main(String[] args) {
        boolean a=false;
        game g=new game();
        while(!a){
            g.take();
            a=g.guesses();
        }
    }
}
