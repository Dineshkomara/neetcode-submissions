public class Solution {
    public int[] ProductExceptSelf(int[] nums) {
        var lp =new int[nums.Length];
        var p = 1;
        for(var i=0; i< nums.Length;i++){
            lp[i]=p;
            p*= nums[i];
        }
        p=1;
        for(int i = nums.Length-1; i >=0 ; i--){
            int val = nums[i];
            nums[i] = p*lp[i];
            p *= val;
        }
        return nums;
    }
}
