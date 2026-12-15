def two_sum(num, target):
        seen={}
        for i, n in enumerate(num):
                if target-n in seen:
                        return [seen[target-n], i]
                else:
                        seen[n] = i


nums = [2,7,11,15]
target = 9
print(two_sum(nums, target))