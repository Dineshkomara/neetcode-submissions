public class Solution {
    public bool IsValidSudoku(char[][] board) {
        var rows = new List<HashSet<char>>();
        var cols = new List<HashSet<char>>();
        var boxes = new List<HashSet<char>>();
        for(int i =0 ; i < 9; i++){
            rows.Add(new HashSet<char>());
            cols.Add(new HashSet<char>());
            boxes.Add(new HashSet<char>());
        }
        for(int i =0 ; i < 9; i++){
            for (int j =0 ; j < 9 ; j++){
                if (board[i][j] != '.'){
                    if (!rows[i].Add(board[i][j]) || !cols[j].Add(board[i][j]) || !boxes[((i/3)*3) +(j/3)].Add(board[i][j])){
                        return false;
                    }
                }
            }
        }
        return true;
    }
}