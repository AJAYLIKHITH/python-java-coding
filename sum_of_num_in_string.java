public class sum_of_num_in_string {
        public static int findSum(String s) {
            int sum = 0;      // final sum of numbers
            String num = "";  // temporary string to store digits
    
            for (int i = 0; i < s.length(); i++) {
                char ch = s.charAt(i);
    
                if (Character.isDigit(ch)) {
                    num += ch; // build number
                } else {
                    if (!num.equals("")) {
                        sum += Integer.parseInt(num);
                        num = ""; // reset for next number
                    }
                }
            }
    
            // if string ends with a number, add it
            if (!num.equals("")) {
                sum += Integer.parseInt(num);
            }
    
            return sum;
        }
    
        public static void main(String[] args) {
            System.out.println(findSum("1abc23"));      // Output: 24
            System.out.println(findSum("geeks4geeks")); // Output: 4
            System.out.println(findSum("123abc45"));    // Output: 168
        }
    }
