# Ищет все пары чисел из списка, сумма которых равна target_sum

def sum_of_two(nums, target_sum):
    n = len(nums)
    result = []

    for i in range(0, n):
        if nums[i] > target_sum:
            break

        for j in range(i+1, n):
            if (nums[i] + nums[j]) == target_sum:
                result.append((nums[i], nums[j])) 
            elif (nums[i] + nums[j]) > target_sum:
                break

    return result

matches = sum_of_two([1,2,3,5,6,7,9,11,12,14,17,21,22,23,29,31,32,33,36,37,41], 44)
if len(matches) == 0:
    print("No matches found")
else:
    print(matches)