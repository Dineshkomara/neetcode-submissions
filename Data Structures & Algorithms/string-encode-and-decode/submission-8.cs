public class Solution {

    public string Encode(IList<string> strs) {
        var sb = new StringBuilder("");
        foreach(var word in strs){
            sb.Append(Convert.ToString(word.Length));
            sb.Append("@");
            sb.Append(word);
        }
        return sb.ToString();
    }

    public List<string> Decode(string s) {
        var res = new List<string>();
        var index = 0;
        while (index < s.Length){
            var sb = new StringBuilder("") ;
            while(s[index] != '@'){
                sb.Append( s[index++]);
            }
            var count = int.Parse(sb.ToString());
            res.Add(s.Substring(index+1,count));
            index = index +1+count;
        }
        return res;
   }
}
