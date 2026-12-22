
arr = []
n = int(input("Enter number of Array elements: "))

for i in range(n):
    arr.append(int(input("Enter element: ")))

def binary_search(arr, key):

    low = 0
    high = len(arr)-1

    while low <= high:
        mid = (low+high)//2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid+1
        else:
            high = mid-1

    return -1

key = int(input("Enter element to search: "))

result = binary_search(arr, key)

print(f"Element is present at index {result}" if result != -1 else "Element is not present in array")
