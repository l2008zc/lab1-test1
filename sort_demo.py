"""
任务1.4：由 AI 根据注释生成的排序代码示例。
注释提示词：用 Python 实现一个快速排序函数，要求：
1) 对整数列表升序排序；2) 不修改原列表；3) 包含边界情况处理；4) 附带简单测试。
"""


def quick_sort(nums):
    """返回 nums 升序排序后的新列表（不改动原列表）。"""
    if len(nums) <= 1:
        return list(nums)
    pivot = nums[len(nums) // 2]
    left = [x for x in nums if x < pivot]
    middle = [x for x in nums if x == pivot]
    right = [x for x in nums if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


if __name__ == "__main__":
    data = [5, 2, 9, 1, 5, 6, -3]
    print("原列表:", data)
    print("排序后:", quick_sort(data))
    print("原列表未被修改:", data)
