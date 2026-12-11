def two_sum(nums, target):
    record = {}  # 哈希表
    for i in range(len(nums)):
        value = target - nums[i]  # 所需差值
        if value in record:
            return [record[value], i]  # 返回下标
        record[nums[i]] = i  # 保存当前数字
    return []  # 无解
nums = [2, 7, 11, 15]
print(two_sum(nums, 9))
