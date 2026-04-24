package java_practice;

public class getter_setters {
     private String name;
    private int age;

    // Setter for name
    public void setName(String n) {
        name = n;
    }

    // Getter for name
    public String getName() {
        return name;
    }

    // Setter for age
    public void setAge(int a) {
        age = a;
    }

    // Getter for age
    public int getAge() {
        return age;
    }
}
class Demo {
    public static void main(String[] args) {

        getter_setters obj = new getter_setters();

        obj.setAge(30);
        obj.setName("Ajay");

        System.out.println(obj.getName() + " : " + obj.getAge());
    }
}