"""You are keeping the scores for a baseball game with strange rules. 
At the beginning of the game, you start with an empty record.
You are given a list of strings operations, where operations[i] is the ith operation 
you must apply to the record and is one of the following:

    An integer x.
        Record a new score of x.
    '+'.
        Record a new score that is the sum of the previous two scores.
    'D'.
        Record a new score that is the double of the previous score.
    'C'.
        Invalidate the previous score, removing it from the record.

Return the sum of all the scores on the record after applying all the operations.

The test cases are generated such that the answer and all intermediate calculations fit in a 32-bit integer and 
that all operations are valid."""
class Solution:
    def calPoints(self, operations: list[str]) -> int:
        record = []
        for i in operations:
            if (i.isdigit()or (i[0]=="-" and i[1].isdigit())):
                record.append(int(i))
            elif i=="+":
                record.append(int(record[-1])+int(record[-2]))
            elif i=="D":
                record.append(int(record[-1])*2)
            elif i=="C":
                record.pop()
        return sum(record)
print(Solution().calPoints(["5","-2","4","C","D","9","+","+"]))