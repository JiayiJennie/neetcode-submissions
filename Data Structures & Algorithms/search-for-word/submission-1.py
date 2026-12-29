class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])

        if len(word) == 0:
            return True

        def dfs(x,y,word):
            found = False
            if board[x][y] == word[0]:
                board[x][y] = ""
                if len(word) == 1:
                    return True
                if x-1 >= 0:
                    if dfs(x-1,y,word[1:]):
                        found = True
                if y-1 >= 0:
                    if dfs(x,y-1,word[1:]):
                        found = True
                if x+1 < m:
                    if dfs(x+1,y,word[1:]):
                        found = True
                if y+1 < n:
                    if dfs(x,y+1,word[1:]):
                        found = True 
                board[x][y] = word[0]
            return found
        
        for i,row in enumerate(board):
            for j,_ in enumerate(row):
                if dfs(i,j,word):
                    return True
        return False

        