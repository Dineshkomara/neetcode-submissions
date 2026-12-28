public class Solution {
    public bool hasDuplicate(int[] nums) {
        var map = new HashSet<int>();
        foreach(int i in nums){
            if(map.Contains(i)){
                return true;
            }
            map.Add(i);
        }
        return false;
    }
}