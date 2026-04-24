package java_practice;

abstract  class anomynous_inner {
    abstract void display();
    
}
class test{
    public static void main(String[] args) {
        anomynous_inner obj = new anomynous_inner() {
            void display() {
                System.out.println("In anonymous inner class");
            }
        };
        obj.display();
    }
}
