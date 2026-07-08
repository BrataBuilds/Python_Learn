# For a given set ['a','b','c'] find its power set i.e. set of all subsets.
# There must be 2^n subsets of a set.
'''
This solution adds one element of parent set to all the elements of the result set.
This ensures all possible solutions are generated given if the result set has at least one
empty set at initialisation
'''

Set = ['a','b','c','d',"e"]
Subset = []
Result = [[]]

for i in Set:
    for j in range(len(Result)):
        Result.append(Result[j]+[i])
# Result.sort(key=len)
for i in Result:
    print(i)
print("Length is: "+str(len(Result)))
if (len(Result))!=2**len(Set):
    print("Invalid Result")
