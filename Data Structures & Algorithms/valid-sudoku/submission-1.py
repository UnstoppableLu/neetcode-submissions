class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # the trick is too keep track of values using dictionaries of sets
        # we iterate through the nested array 
        # if we see a . we continue
        # we ask if the value is in the dictionaries
        # otherwise we append it to the dictionary
        # the key will be the corresponding row, column, or square

        from collections import defaultdict

        rows = defaultdict(set)
        columns = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    continue
                if (
                    board[r][c] in rows[r] or
                    board[r][c] in columns[c] or
                    board[r][c] in squares[(r//3, c//3)]):
                        return False
                rows[r].add(board[r][c])
                columns[c].add(board[r][c])
                squares[(r//3, c//3)].add(board[r][c])
        return True