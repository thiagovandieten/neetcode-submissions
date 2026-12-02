class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        indexesToDelete = []
        for i in range(len(nums)):
            if nums[i] == val:
                indexesToDelete.append(i)

        offset = 0
        for i in range(len(indexesToDelete)):
            nums.pop(indexesToDelete[i] - offset)
            offset += 1

        return len(nums)
