import heapq

def min_cost_to_connect_cables(nums):
    heapq.heapify(nums)  # мін-купа
    total_cost = 0
    steps = []

    while len(nums) > 1:
        a = heapq.heappop(nums)
        b = heapq.heappop(nums)
        cost = a + b
        total_cost += cost
        heapq.heappush(nums, cost)
        steps.append((a, b, cost))

    return total_cost, steps


nums = [5, 7, 3, 16, 13, 1, 2]
result, steps = min_cost_to_connect_cables(nums)

print("Кроки об’єднання:")
for a, b, c in steps:
    print(f"{a} + {b} = {c}")

print("\nЗагальна мінімальна вартість:", result)


