from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        words = set(wordList)
        count = 0
        alpha = "abcdefghijklmnopqrstuvwxyz"

        if endWord not in words:
            return 0
        
        q = deque()
        q.append((beginWord, 1))

        while q:
            curr, length = q.popleft()
            if curr == endWord:
                return length
            
            for i in range(len(curr)):
                for letter in alpha:
                    word = curr[:i] + letter + curr[i+1:]
                    if word in words:
                        q.append((word, length+1))
                        if curr in words:
                            words.remove(curr)
        
        return 0


