def freq(nums, k):
    count = {}
    for n in nums:
        count[n] = count.get(n, 0) + 1
    return sorted(count, key=count.get, reverse=True)[:k]

nums = [1,1,2,2,2,3]
k=2

print(freq(nums, k))