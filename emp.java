public class emp {
    int sal;
    String name;
    public int getsal(){
        return sal;
    }
    public void setsal(int n){
        sal=n;
    }
    public static void main(String[] args) {
        emp e = new emp();
        System.out.println(e.name="ajay");
        e.setsal(190);
        System.out.println(e.getsal());
    }
}
