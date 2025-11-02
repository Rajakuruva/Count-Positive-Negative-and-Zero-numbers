# Count Positive, Negative, and Zero Elements in an Array

def count_positive_negative_and_zero_values(array):
    if len(array)==0:
        return 0, 0, 0
    
    p_count = 0
    n_count = 0
    z_count = 0
    
    for num in array:
        if num < 0:
            n_count+=1
        elif num>0:
            p_count+=1
        else:
            z_count+=1
    return p_count, n_count, z_count


array_data1 = [1, 2, 3, 4, 5, 6]
p_count_1, n_count_1, z_count_1 = count_positive_negative_and_zero_values(array_data1)

array_data2 = []
p_count_2, n_count_2, z_count_2 = count_positive_negative_and_zero_values(array_data2)

array_data3 = [-1, -2, -3, -4, -5, -6]
p_count_3, n_count_3, z_count_3 = count_positive_negative_and_zero_values(array_data3)

array_data4 = [-1, 2, -3, -4, 5, 6]
p_count_4, n_count_4, z_count_4 = count_positive_negative_and_zero_values(array_data4)

array_data5 = [0, 0, 0, 0]
p_count_5, n_count_5, z_count_5 = count_positive_negative_and_zero_values(array_data5)

array_data6 = [0, -1, 2, 3, 0, -4, 6]
p_count_6, n_count_6, z_count_6 = count_positive_negative_and_zero_values(array_data6)

# print(f"Case1: Positive: {p_count_1}, Negative {n_count_1} and Zero {z_count_1}")
# print(f"Case2: Positive: {p_count_2}, Negative {n_count_2} and Zero {z_count_2}")
# print(f"Case3: Positive: {p_count_3}, Negative {n_count_3} and Zero {z_count_3}")
# print(f"Case4: Positive: {p_count_4}, Negative {n_count_4} and Zero {z_count_4}")
# print(f"Case5: Positive: {p_count_5}, Negative {n_count_5} and Zero {z_count_5}")
# print(f"Case6: Positive: {p_count_6}, Negative {n_count_6} and Zero {z_count_6}")

# Time Complexity: O(n)
# Space Complexity: O(1)

import copy

data = [0, -1, 2, 3, 0, -4, 6]
another_array = data[::]
second_array = copy.deepcopy(data)
print("Another : ", another_array)
print("Second Another : ", second_array)
