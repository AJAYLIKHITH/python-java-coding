public class count_bin_sub_str{
    public static void main(String[] args) {
        String S="10101";
    int ones = 0;
    for (int i = 0; i < S.length(); i++) {
        if (S.charAt(i) == '1') ones++;
    }
    System.out.println((ones * (ones - 1)) / 2);
}
}
