def lengthOfLIS(nums):
    if not nums:
        return 0

    res = []

    for n in nums:
        i = 0
        j = len(res)

        # binary search
        while i < j:
            mid = (i + j) // 2
            if res[mid] < n:
                i = mid + 1
            else:
                j = mid

        if i == len(res):
            res.append(n)
        else:
            res[i] = n

    return len(res)


print(lengthOfLIS([0, 1, 0, 3, 2, 3]))  # 4
print(lengthOfLIS([7, 7, 7, 7, 7]))     # 1
print(lengthOfLIS([]))                   # 0
