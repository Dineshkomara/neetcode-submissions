public class Solution {
    public int[] TopKFrequent(int[] nums, int k) {
        var map = new Dictionary<int,int>();
        foreach(var i in nums){
            if (map.ContainsKey(i)){
                map[i]++;
            }else{
                map[i]=1;
            }
        }
        var freq = new List<int>[nums.Length+1];
        for (int i = 0; i < freq.Length; i++) {
            freq[i] = new List<int>();
        }
        foreach(var (key, value) in map){
            freq[value].Add(key);
        }
        var result = new int[k];
        var index = 0;
        for(int i = freq.Length-1; i >=0 && index < k; i--){
            foreach(var j in freq[i]){
                result[index++]=j;
                if (index == k){
                    return result;
                }
            }
        }
        return result;

    }
}
