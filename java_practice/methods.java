package java_practice;
class methods{
public int add(int... args){
int sum=0;
for(int i:args){
sum+=i;
}
return sum;
}
}

class main{
public static void main(String[] args){
    methods m=new methods();
    System.out.println(m.add(1,2,3,4,5,5));
}}
