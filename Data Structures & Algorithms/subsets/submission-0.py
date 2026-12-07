class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result=[]

        def backtrack(index, path):
            #base condition
            if index == len(nums):
                result.append(path[:])
                return

            #constraint --> no contraint
            
            #backtracking step
            path.append(nums[index])
            backtrack(index + 1, path)

            path.pop()
            backtrack(index+1, path)

        backtrack(0,[])
        return result