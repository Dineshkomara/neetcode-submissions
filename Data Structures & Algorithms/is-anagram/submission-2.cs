public class Solution {
    public bool IsAnagram(string s, string t) {
        if(s.Length != t.Length){
            return false;
        }
        var arr = new int[26];
        for(int i =0; i < s.Length; i++){
            arr[(int)s[i] -97]++;
        
            arr[(int)t[i] - 97]--;
        }
        foreach(int i in arr){
            if (i != 0){
                return false;
            }
        }
        return true;
    }
}
