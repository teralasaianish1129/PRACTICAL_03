def max_heapify(arr, heap_size, root_idx):
    """
    Maintains the max heap property for a subtree rooted at root_idx.
    """
    largest = root_idx
    left_child = 2 * root_idx + 1
    right_child = 2 * root_idx + 2

    if left_child < heap_size and arr[left_child] > arr[largest]:
        largest = left_child

    if right_child < heap_size and arr[right_child] > arr[largest]:
        largest = right_child

    if largest != root_idx:
        arr[root_idx], arr[largest] = arr[largest], arr[root_idx]
        max_heapify(arr, heap_size, largest)


def heap_sort(arr):
    """
    Sorts an array in ascending order using Max Heap Sort.
    """
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        max_heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        
        max_heapify(arr, i, 0)
        
    return arr


if __name__ == "__main__":
    unsorted_data = [12, 11, 13, 5, 6, 7]
    print(f"Original array: {unsorted_data}")
    
    sorted_data = heap_sort(unsorted_data)
    print(f"Sorted array:   {sorted_data}")
