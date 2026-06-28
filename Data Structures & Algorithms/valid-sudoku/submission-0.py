class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        hash_row = {}
        hash_col = {}
        hash_box = {}
        #creation of dictionaries
        for k in range(9):
            hash_row[k] = set()
            hash_col[k] = set()
        
        for i in range(3):
            for j in range(3):
                hash_box[(i,j)] =set()

        
        for i in range(9):
            for j in range(9):
                if board[i][j] == '.' :
                    continue;
                if (board[i][j] in hash_row[i]) or (board[i][j] in hash_col[j]):
                    return False
                hash_row[i].add(board[i][j])
                hash_col[j].add(board[i][j])

                box_key = (i//3,j//3)
                if board[i][j] in hash_box[box_key]:
                    return False
                hash_box[box_key].add(board[i][j])
        
        return True