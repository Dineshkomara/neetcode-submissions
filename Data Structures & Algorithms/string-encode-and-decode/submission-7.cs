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
            var count = "";
            while(s[index] != '@'){
                count = count + s[index++];
            }
            res.Add(s[(index+1)..(index+1+int.Parse(count))]);
            index = index +1+int.Parse(count);
        }
        return res;
   }
}
