import java.util.HashMap;

public class roman_to_Integer {
    public int romanToDecimal(String s) {
        // code here
        int sum=0;
        HashMap<Character,Integer> hs=new HashMap<>();
        hs.put('I',1);
        hs.put('V',5);
        hs.put('X',10);
        hs.put('L',50);
        hs.put('C',100);
        hs.put('D',500);
        hs.put('M',1000);
        for(int i=0;i<s.length();i++){
            int val = hs.get(s.charAt(i));

            // if next value is larger → subtract this one
            if(i+1 < s.length() && val < hs.get(s.charAt(i+1))){
                sum -= val;
            } else {
                sum += val;
            }
        }
        return sum;
    }
}

