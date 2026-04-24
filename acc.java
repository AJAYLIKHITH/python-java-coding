public class acc {
    private int radius;
    private int height;
    public acc(int radius,int height){
        this.radius=radius;
        this.height=height;
    }
    /*public acc(){
       return radius;
    }
    public int geth(){
        return height;
     }*/
     public double area(){
        return 2 * Math.PI * radius * height+2 * Math.PI* radius*radius;
     }
     public double volume(){
        return Math.PI*radius*radius*height;
     }
    public static void main(String[] args) {
        acc a=new acc(9,12);
        //a.set(9,12);
        System.out.println(a.area());
        System.out.println(a.volume());
        
    }
}
