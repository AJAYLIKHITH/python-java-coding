package java_practice;
enum laptop{
    dell(200),hp(300),asus(450),lenova(150);
    int price;
    private laptop(int price){
        this.price = price;
    }
}
public class enum_laptop {
    public static void main(String[] args) {
        laptop[] l=laptop.values();
        for(int i=0;i<l.length;i++){
            System.out.println(l[i]+":"+l[i].price);
        }
    }
}
