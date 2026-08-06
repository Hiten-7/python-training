# Function to find nth smallest and nth largest
def find_nth_elements(lst, n):
    if n > len(lst) or n <= 0:
        return "Invalid value of n"

    # Sort the list
    lst_sorted = sorted(lst)

    nth_smallest = lst_sorted[n - 1]
    nth_largest = lst_sorted[-n]

    return nth_smallest, nth_largest


# Example usage
numbers = [10, 5, 20, 8, 15, 3]
n = int(input("Enter value of n: "))

result = find_nth_elements(numbers, n)

if isinstance(result, tuple):
    print("Nth smallest number:", result[0])
    print("Nth largest number:", result[1])
else:
    print(result)

