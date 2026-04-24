public class reverse_string {
    public static void main(String[] args) {
        String str="Abba";
        StringBuilder sb=new StringBuilder();
        sb.append(str);
        System.out.println(sb.toString());
        System.out.println(sb.reverse().toString());
        str.charAt(0);
    }
}
