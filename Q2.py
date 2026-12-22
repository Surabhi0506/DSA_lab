
arr = []
n = int(input("Enter number of Array elements: "))

for i in range(n):
    arr.append(int(input("Enter element: ")))

def partition(arr, low, high):
    if low >= high:
        return

    pivot = arr[low]
    i = low + 1
    j = high

    while i <= j:
        while i <= j and arr[i] <= pivot:
            i += 1

        while i <= j and arr[j] > pivot:
            j -= 1

        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]

    arr[low], arr[j] = arr[j], arr[low]

    partition(arr, low, j - 1)
    partition(arr, j + 1, high)

    return j

partition(arr, 0, len(arr) - 1)
print(arr)
