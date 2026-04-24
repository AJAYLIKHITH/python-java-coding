public class sq {
    int side;
    public void side(int sd){
        side = sd;
    }
    public int square(){
        return side*side;
    }
    public int perimeter(){
        return 4*side;
    }
    public static void main(String[] args) {
        sq s=new sq();
        s.side(2);
        System.out.println(s.side);
        System.out.println(s.square());
        System.out.println(s.perimeter());
    }
}
