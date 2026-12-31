class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        cols = collections.defaultdict(set) ## create a dictionary where each column automatically gets its own empty set 
        rows = collections.defaultdict(set)

        squares=collections.defaultdict(set)   ##key =(r/3,c/3 )

        for r in range (9): ## to visit in every cell in the 9 * 9 board 
            for c in range (9):
                if board[r][c]==".":   ## if curent sudoku cell is empty , skip and move to next 
                    continue 
                ## check if the number has already appeared in its row, column or 3* 3 box
                if (board[r][c] in rows[r] or ## rows[r ]  is a set containing the numbers that we have already visited in row r 
                    board [r][c] in cols[c] or 
                    board[r][c] in squares [(r//3,c//3)]):

                    return False 

                cols[c].add(board[r][c])  ##
                rows[r].add(board[r][c]) ## as we looop through we updating the cols,row and square set value 
                squares[(r//3, c//3)].add(board[r][c])  ##   




        return True 

