public class ele_right_small_left_great {
        public int findElement(int[] arr) {
            // code here
            int found=0;
            for(int i=1;i<arr.length-1;i++){
                for(int j=i-1;j>=0;j--){
                    if(arr[j]>arr[i]){
                        found=1;
                        break;
                    }
                }
                for(int k=i+1;k<arr.length;k++){
                    if(arr[k]<arr[i]){
                        found=1;
                        break;
                    }
                }
                if(found==0){
                    return arr[i];
                }
                found=0;
            }
            return -1;
        }
    }
