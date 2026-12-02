class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
     #We need uniqueness
     # We need to keep track of all Row and col combos

     rows = collections.defaultdict(set)
     cols =  collections.defaultdict(set)
     square = collections.defaultdict(set)
     # when we do in div
     # if we divide our index by 3 then we can get the coords of the square
     

     # we know the dimensions of the square 9x9

     for r in range(9):
        for c in range(9):
            if board[r][c] == ".":
                continue
            if(board[r][c] in rows[r] or
               board[r][c] in cols[c] or
               board[r][c] in square[(r//3, c//3)] ):
               return False
            rows[r].add(board[r][c])
            cols[c].add(board[r][c])
            square[(r//3, c//3)].add(board[r][c])
     return True


        
        