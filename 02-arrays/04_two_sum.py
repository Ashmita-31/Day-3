# ============================================================
# File: 04_two_sum.py
# Topic: Two Sum problem (very common interview question)
# ============================================================

# Brute force approach (O(n²))
def two_sum(arr, target):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                return True
    return False

arr = [2, 7, 11, 15]
target = 9

print(two_sum(arr, target))   # True because 2 + 7 = 9

# Better approach using set (O(n))
def two_sum_better(arr, target):
    seen = set()
    for num in arr:
        if target - num in seen:
            return True
        seen.add(num)
    return False

print(two_sum_better(arr, target))


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am learning DSA. Explain the Two Sum problem from 04_two_sum.py.

Please cover:
1. Why is the brute force approach slow?
2. How does the set approach work?
3. Time and space complexity of both methods
4. What if the array has duplicates?
5. Give the full solution that returns the indices instead of True/False
6. 3 similar problems that use the same idea
"""
*******************************************************************************************************************************************************************************************************************
*******************************************************************************************************************************************************************************************************************
Topic: Two Sum Problem (`04_two_sum.py`)

 1. Why is the brute force approach slow?
The brute force approach checks every possible pair of elements in an array to find whether their sum equals the target value.
It uses two nested loops to compare each element with the remaining elements.

**Python Code:**

```python
def two_sum(arr, target):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                return True
    return False


arr = [2, 7, 11, 15]
target = 9

print(two_sum(arr, target))
```

**Output:**
```text
True
```

**Explanation:**

- The outer loop selects the first element.
- The inner loop checks the remaining elements.
- If the sum of two elements equals the target, it returns `True`.
- Otherwise, it continues checking all possible pairs.
- If no pair is found, it returns `False`.

**Why is it slow?**

1. It uses two nested loops.
2. It checks many possible combinations.
3. The number of comparisons increases as the array size increases.

**Time Complexity:** O(n²)

**Auxiliary Space Complexity:** O(1)
*******************************************************************************************************************************************************************************************************************
2. How does the set approach work?
The set approach is an optimized method used to solve the Two Sum problem.

It uses a Python set to store previously visited elements and checks whether the required complement is already present.

**Python Code:**

```python
def two_sum_better(arr, target):
    seen = set()

    for num in arr:
        complement = target - num

        if complement in seen:
            return True

        seen.add(num)

    return False


arr = [2, 7, 11, 15]
target = 9

print(two_sum_better(arr, target))
```

**Output:**
```text
True
```

**Explanation:**

1. Create an empty set called `seen`.
2. Traverse the array one element at a time.
3. Calculate the complement using `target - num`.
4. Check whether the complement exists in the set.
5. If it exists, return `True`.
6. Otherwise, add the current number to the set.
7. If no pair is found, return `False`.

**Example:**

Array = `[2, 7, 11, 15]`

Target = `9`

| Current Number | Complement | Set Before Checking | Result |
|---|---:|---|---|
| 2 | 7 | Empty | Add 2 |
| 7 | 2 | {2} | Found! |

Since 2 + 7 = 9, the function returns `True`.

**Advantages:**
- Faster than the brute force approach.
- Avoids checking every possible pair.
- Uses a set for efficient membership checking.
*******************************************************************************************************************************************************************************************************************
3. Time and space complexity of both methods.
Time complexity describes how the execution time increases as the input size increases.

Space complexity describes how much additional memory an algorithm uses.

**Comparison:**

| Method | Time Complexity | Auxiliary Space |
|---|---|---|
| Brute Force | O(n²) | O(1) |
| Set Approach | O(n) average | O(n) |

**Brute Force Approach:**
- Uses two nested loops.
- Checks multiple pairs.
- Takes O(n²) time.
- Uses O(1) auxiliary space.

**Set Approach:**
- Uses one loop and a set.
- Checks complements using set membership.
- Takes O(n) average time.
- Uses O(n) auxiliary space.

**Conclusion:** The set approach is generally faster because it reduces the average time complexity from O(n²) to O(n), using additional memory.
  *******************************************************************************************************************************************************************************************************************
 4. What if the array has duplicates?
An array can contain duplicate elements. The Two Sum problem can still work correctly with duplicates.

The set approach handles duplicates because a set stores only unique values.

**Example:**

```python
arr = [3, 3, 5, 8]
target = 6
```

The required pair is 3 + 3 = 6.

**Python Code:**

```python
def two_sum_better(arr, target):
    seen = set()

    for num in arr:
        complement = target - num

        if complement in seen:
            return True

        seen.add(num)

    return False


arr = [3, 3, 5, 8]
target = 6

print(two_sum_better(arr, target))
```

**Output:**
```text
True
```

**Explanation:**

1. The first 3 is added to the set.
2. When the second 3 is visited, its complement is also 3.
3. The set already contains 3.
4. Therefore, the function returns `True`.

**Important:** The algorithm checks the set before adding the current element. This ensures that the same array element is not used twice.
*******************************************************************************************************************************************************************************************************************
 5. Give the full solution that returns the indices instead of True/False.
Instead of returning `True` or `False`, we can return the indices of the two elements whose sum equals the target.

We can use a dictionary to store each number and its index.

**Python Code:**

```python
def two_sum_indices(arr, target):
    seen = {}

    for i, num in enumerate(arr):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []


arr = [2, 7, 11, 15]
target = 9

print("Indices:", two_sum_indices(arr, target))
```

**Output:**
```text
Indices: [0, 1]
```

**Explanation:**

1. Create an empty dictionary called `seen`.
2. Use `enumerate()` to get both the index and value.
3. Calculate the complement using `target - num`.
4. Check whether the complement exists in the dictionary.
5. If it exists, return the stored index and current index.
6. Otherwise, store the current number and its index.
7. If no pair is found, return an empty list.

**Example:**

Array = `[2, 7, 11, 15]`

Target = `9`

- Index 0 contains 2.
- Required complement = 9 - 2 = 7.
- Store `{2: 0}`.
- Index 1 contains 7.
- Required complement = 9 - 7 = 2.
- The dictionary already contains 2 at index 0.
- Therefore, return `[0, 1]`.

**Time Complexity:** O(n) average.

**Auxiliary Space Complexity:** O(n).
*******************************************************************************************************************************************************************************************************************
 6. Give 3 similar problems that use the same idea.
 Problem 1: Contains Duplicate

Check whether an array contains any duplicate elements.

**Python Code:**

```python
def contains_duplicate(arr):
    seen = set()

    for num in arr:
        if num in seen:
            return True

        seen.add(num)

    return False


arr = [1, 2, 3, 2, 5]

print(contains_duplicate(arr))
```

**Output:**
```text
True
```

**Explanation:** A set stores previously visited elements. If an element appears again, a duplicate is found.

**Time Complexity:** O(n) average.

**Auxiliary Space Complexity:** O(n).

#### Problem 2: Intersection of Two Arrays

Find the common elements between two arrays.

**Python Code:**

```python
def intersection(arr1, arr2):
    seen = set(arr1)
    result = []

    for num in arr2:
        if num in seen and num not in result:
            result.append(num)

    return result


arr1 = [1, 2, 3, 4]
arr2 = [3, 4, 5, 6]

print(intersection(arr1, arr2))
```

**Output:**
```text
[3, 4]
```

**Explanation:** A set is used to check whether elements from the second array are present in the first array.

**Time Complexity:** O(n + m) average for the set-based membership approach, excluding the small result-list duplicate check.

**Auxiliary Space Complexity:** O(n + k), where k is the number of common elements.

#### Problem 3: Pair with a Given Sum in a Sorted Array

Find whether two elements in a sorted array add up to a target using two pointers.

**Python Code:**

```python
def pair_sum(arr, target):
    left = 0
    right = len(arr) - 1

    while left < right:
        total = arr[left] + arr[right]

        if total == target:
            return True

        elif total < target:
            left += 1

        else:
            right -= 1

    return False


arr = [1, 2, 4, 6, 8, 10]
target = 10

print(pair_sum(arr, target))
```

**Output:**
```text
True
```

**Explanation:**
- Start with two pointers at opposite ends.
- Calculate the sum of both elements.
- If the sum equals the target, return `True`.
- If the sum is smaller, move the left pointer forward.
- If the sum is greater, move the right pointer backward.

**Time Complexity:** O(n).

**Auxiliary Space Complexity:** O(1).

*******************************************************************************************************************************************************************************************************************
*******************************************************************************************************************************************************************************************************************
