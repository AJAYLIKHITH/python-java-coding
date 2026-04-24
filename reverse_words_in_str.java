import java.util.ArrayList;
// import java.util.Arrays;
import java.util.Collections;

public class reverse_words_in_str {
        public static void main(String[] args) {
            String s="i.like.this.program.very.much";
            String[] parts = s.split("\\.");
            ArrayList<String> words = new ArrayList<>();
            for (String word : parts) {
                if (!word.isEmpty()) {
                    words.add(word);
                }
            }
            
            // Step 3: reverse the list
            Collections.reverse(words);
            
            // Step 4: join with "."
            System.out.println(String.join(".", words));
        }
    }
    
