class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        from collections import defaultdict

        rows = defaultdict(set) # the key will be the row number and the value the element at the row
        cols = defaultdict(set)
        square = defaultdict(set) # the key is the tuple (r/3, c/3) and the value the element at the square

        for row in range(9):
            for col in range(9):
                if(board[row][col] == '.'):
                    continue
                if(board[row][col] in rows[row] or
                board[row][col] in cols[col] or
                board[row][col] in square[(row//3, col//3)]):
                    return False
                rows[row].add(board[row][col])
                cols[col].add(board[row][col])
                square[(row//3,col//3)].add(board[row][col])
        return True