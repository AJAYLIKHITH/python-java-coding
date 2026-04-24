public class cell {
    public String ring(){
        return "ringing...";
    }
    public String vib(){
        return "vibrating...";
    }
    public static void main(String[] args) {
        cell c=new cell();
        System.out.println(c.ring());
        System.out.println(c.vib());
    }
}
