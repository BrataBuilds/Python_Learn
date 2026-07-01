'''
1832. Check if the Sentence Is Pangram
A pangram is a sentence where every letter of the English alphabet appears at least once.
Given a string sentence containing only lowercase English letters, return true if sentence is a pangram, or false otherwise.
'''
class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        alphabets = "abcdefghijklmnopqrstuvwxyz"
        for i in alphabets:
            if (sentence.find(i)!=-1):
                continue
            else:
                return False
        return True
    
print(Solution().checkIfPangram(sentence="thequickbrownfoxjumpsoverthelazydog"))