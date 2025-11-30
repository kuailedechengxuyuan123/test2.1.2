# test_linear_search.py
import pytest
from linear_search import linear_search


# ------------------------------
# 1. 循环外部测试法（边界条件）
# ------------------------------
def test_linear_search_external():
    # 用例1：空数组（循环执行0次）
    assert linear_search([], 5) == -1

    # 用例2：数组只有1个元素，目标存在（循环执行1次）
    assert linear_search([3], 3) == 0

    # 用例3：数组只有1个元素，目标不存在（循环执行1次）
    assert linear_search([3], 5) == -1

    # 用例4：目标在数组第1个位置（循环执行1次）
    assert linear_search([1, 2, 3, 4], 1) == 0

    # 用例5：目标在数组最后1个位置（循环执行n次，n为数组长度）
    assert linear_search([1, 2, 3, 4], 4) == 3

    # 用例6：目标不在数组中（循环执行n次）
    assert linear_search([1, 2, 3, 4], 5) == -1


# ------------------------------
# 2. 循环内部测试法（路径覆盖）
# ------------------------------
def test_linear_search_internal():
    # 用例7：目标在数组中间位置（覆盖循环内部的if成立路径）
    arr = [10, 20, 30, 40, 50]
    assert linear_search(arr, 30) == 2  # 第3个元素（索引2）

    # 用例8：数组中有重复元素，目标是重复元素的第1个（覆盖if成立后found=True，循环提前退出）
    arr = [5, 3, 8, 3, 2]
    assert linear_search(arr, 3) == 1  # 第1次出现的索引1（不是索引3）

    # 用例9：数组中有重复元素，目标是重复元素的最后1个（覆盖if成立后，循环是否继续执行）
    arr = [5, 3, 8, 3, 2]
    assert linear_search(arr, 2) == 4  # 最后1个元素，循环执行5次

    # 用例10：目标比数组中所有元素都小（覆盖循环内部if不成立的路径）
    arr = [10, 20, 30]
    assert linear_search(arr, 5) == -1

    # 用例11：目标比数组中所有元素都大（覆盖循环内部if不成立的路径）
    arr = [10, 20, 30]
    assert linear_search(arr, 35) == -1