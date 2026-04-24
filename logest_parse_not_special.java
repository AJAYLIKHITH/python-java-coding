// import java.util.Arrays;
// import java.lang.reflect.Array;
import java.util.Arrays;
// import java.util.Scanner;

public class logest_parse_not_special {
        // String str="This is an example, it should work-right? Yes, it will.";
        // StringBuilder sb=new StringBuilder();
        // String word[]=str.split(" ");
        // System.out.println(Arrays.toString(word));
        // String longest="";
        // for(int i=0;i<str.length();i++){
        //     if(Character.isLetter(str.charAt(i)) || str.charAt(i)==' '){
        //         sb.append(str.charAt(i));
        //     }
        //     else{
        //         if(longest.length()<sb.length()){
        //             longest=sb.toString();
        //             sb.replace(0, sb.length(), "");
        //         }
        //     }
        // }
        // System.out.println(longest);
    public static void main(String[] args) {
        String longestPhrase = "";
        int maxWords = 0;
        String input="This is an example, it should work-right? Yes, it will.";
        // Split the string by one or more punctuation marks or spaces
        // The regex `[,';:"\\-!?. ]+` matches one or more occurrences of any of the specified characters.
        String[] phrases = input.split("[,';:\"\\-!?.]+");
        for (String phrase : phrases) {
            // Remove leading/trailing spaces and handle empty strings
            
            // Count the words in the current phrase
            String[] words = phrase.split(" ");
            int currentWords = words.length;
            
            // If the current phrase is longer, update the longest one
            if (currentWords > maxWords) {
                maxWords = currentWords;
                longestPhrase =phrase;
            }
        }
        System.out.println(Arrays.toString(phrases));
        System.out.println("The longest phrase is: \"" + longestPhrase + "\"");
        
    }
}