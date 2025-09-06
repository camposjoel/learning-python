
def find_first_sum(nums, goal):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == goal:
                return [i, j]
    return None

def find_first_sum_with_dict(nums, goal):
    seen = {} # diccionario para guardar el número y su índice
    for index, value in enumerate(nums):
        missing = goal - value
        if missing in seen:
            return [seen[missing], index]
        seen[value] = index # guardar numero actual a los vistos
    return None

numbers = [4, 5, 6, 2]
goal = 8
# result = find_first_sum(numbers, goal)
result = find_first_sum_with_dict(numbers, goal)
print("Result:", result)