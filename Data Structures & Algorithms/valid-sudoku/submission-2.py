class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #rows
        for row in board:
            seen = set()
            for num in row:
                if num == ".":
                    continue
                if num in seen:
                    return False
                seen.add(num)

        #columns
        for col in range(9):
            seen = set()
            for row in range(9):
                if board[row][col] == ".":
                    continue
                if board[row][col] in seen:
                    return False
                seen.add(board[row][col])
            
        #boxes
        for box in range(3):
            for col in range(3):
                seen = set()
                x = box * 3
                y = col * 3
                for i in range(3):
                    for j in range(3):
                        if board[x+i][y+j] == ".":
                            continue
                        if board[x+i][y+j] in seen:
                            return False
                        seen.add(board[x+i][y+j])
        return True 



