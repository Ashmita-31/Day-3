# ============================================================
# File: 03_reverse_array.py
# Topic: Reverse an array in place using two pointers
# ============================================================

def reverse_array(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        # swap the elements
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

    return arr

arr = [1, 2, 3, 4, 5]
print("Original:", arr)
print("Reversed:", reverse_array(arr))

# -------------------- Practice Exercise --------------------
# Reverse only the first half of the array


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain the two pointer technique used in reverse_array.py in simple words.

Also explain:
1. Why do we use left and right pointers?
2. Why does the loop stop when left < right?
3. Is this approach better than using extra space? Why?
4. Time and space complexity
5. Give 3 more problems that can be solved using two pointers
"""

**************************************************************************************************************************************************************************************************************
**************************************************************************************************************************************************************************************************************
Topic: Reverse an Array Using Two Pointers (`03_reverse_array.py`)

1. Explain the two-pointer technique used in `reverse_array.py` in simple words.

The two-pointer technique is an approach where we use two variables (pointers) to access elements from different positions in an array.

In array reversal, we use:
- `left` pointer to start from the first element.
- `right` pointer to start from the last element.

We swap the elements at both positions and move the pointers towards the middle until they meet or cross each other.

**Example:**

```python
def reverse_array(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]

        left += 1
        right -= 1

    return arr


arr = [1, 2, 3, 4, 5]

print("Original:", arr)
print("Reversed:", reverse_array(arr))
```

**Output:**

```text
Original: [1, 2, 3, 4, 5]
Reversed: [5, 4, 3, 2, 1]
```

**Explanation:**

1. Initialize the left pointer at index 0.
2. Initialize the right pointer at the last index.
3. Swap the elements at the left and right positions.
4. Move the left pointer one step forward.
5. Move the right pointer one step backward.
6. Repeat until both pointers meet or cross.

This reverses the array without creating another array.
**************************************************************************************************************************************************************************************************************
2. Why do we use left and right pointers?

We use left and right pointers to access elements from opposite ends of an array.

- The left pointer starts from the beginning of the array.
- The right pointer starts from the end of the array.
- Both pointers move towards the middle.
- Elements are swapped to reverse the array.

**Example:**

```python
arr = [10, 20, 30, 40, 50]

left = 0
right = len(arr) - 1

arr[left], arr[right] = arr[right], arr[left]

print(arr)
```

**Output:**

```text
[50, 20, 30, 40, 10]
```

**Advantages:**

1. Makes array reversal simple.
2. Avoids using an extra array.
3. Reduces extra memory usage.
4. Efficiently swaps elements.

**Conclusion:** Left and right pointers help us reverse an array by swapping elements from opposite ends.
**************************************************************************************************************************************************************************************************************
3. Why does the loop stop when `left < right`?

The condition `left < right` ensures that swapping continues only until the two pointers meet or cross each other.

- When `left` is smaller than `right`, elements are swapped.
- When both pointers meet, there is no need to swap.
- When the left pointer crosses the right pointer, the array is already reversed.

**Example:**

Original array:

```text
[1, 2, 3, 4, 5]
```

Swapping steps:

```text
Step 1: [5, 2, 3, 4, 1]
Step 2: [5, 4, 3, 2, 1]
```

Now the pointers meet or cross, so the loop stops.

**Conclusion:** The condition `left < right` prevents unnecessary swapping and ensures that every pair of elements is swapped only once.  
**************************************************************************************************************************************************************************************************************
 4. Is this approach better than using extra space? Why?

Yes, the two-pointer approach is better in terms of extra space because it reverses the original array without creating another array.

**Method 1: Using Two Pointers**

```python
arr = [1, 2, 3, 4, 5]

left = 0
right = len(arr) - 1

while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1

print(arr)
```

**Method 2: Using Extra Space**

```python
arr = [1, 2, 3, 4, 5]

reversed_arr = []

for i in range(len(arr) - 1, -1, -1):
    reversed_arr.append(arr[i])

print(reversed_arr)
```

**Output:**

```text
[5, 4, 3, 2, 1]
```

**Comparison:**

| Two-Pointer Method | Extra-Space Method |
|---|---|
| Uses the original array. | Creates another array. |
| Requires O(1) extra space. | Requires O(n) extra space. |
| Reverses in place. | Stores reversed elements separately. |
| More memory efficient. | Uses additional memory. |

**Conclusion:** The two-pointer technique is more memory efficient because it reverses the array in place using constant extra space.
**************************************************************************************************************************************************************************************************************
 5. What is the time and space complexity?

Time Complexity: O(n)

- Each element is processed through swapping.
- The two pointers move towards the middle.
- Approximately half of the array's elements are swapped.
- Therefore, the time complexity is O(n).

**Auxiliary Space Complexity: O(1)**

- Only two extra variables (`left` and `right`) are used.
- No additional array is created.
- Therefore, the auxiliary space complexity is O(1).

**Complexity Summary:**

| Complexity | Value |
|---|---|
| Best Time | O(n) |
| Average Time | O(n) |
| Worst Time | O(n) |
| Auxiliary Space | O(1) |

**Conclusion:** Array reversal using the two-pointer technique takes O(n) time and O(1) auxiliary space.
**************************************************************************************************************************************************************************************************************
 6. Give 3 more problems that can be solved using two pointers.

 Problem 1: Check Whether an Array is a Palindrome

A palindrome array reads the same from left to right and right to left.

```python
def is_palindrome(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        if arr[left] != arr[right]:
            return False

        left += 1
        right -= 1

    return True


arr = [1, 2, 3, 2, 1]

print(is_palindrome(arr))
```

**Output:**

```text
True
```

Problem 2: Find a Pair with a Given Sum in a Sorted Array

Use two pointers to find two numbers whose sum equals the target.

```python
def find_pair(arr, target):
    left = 0
    right = len(arr) - 1

    while left < right:
        total = arr[left] + arr[right]

        if total == target:
            return arr[left], arr[right]

        elif total < target:
            left += 1

        else:
            right -= 1

    return None


arr = [1, 2, 3, 4, 6, 8]
target = 10

print(find_pair(arr, target))
```

**Output:**

```text
(2, 8)
```

Problem 3: Move All Zeros to the End of an Array

Move all zeros to the end while maintaining the order of non-zero elements.

```python
def move_zeros(arr):
    left = 0

    for right in range(len(arr)):
        if arr[right] != 0:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1

    return arr


arr = [0, 1, 0, 3, 12]

print(move_zeros(arr))
```

**Output:**

```text
[1, 3, 12, 0, 0]
```

**Time Complexity:** O(n)

**Auxiliary Space Complexity:** O(1)
**************************************************************************************************************************************************************************************************************
**************************************************************************************************************************************************************************************************************
