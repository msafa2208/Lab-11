def linear_search(arr, target):
    
    for i in range(len(arr)):
       
        if arr[i] == target:
            return i 
    return -1  
numbers = [5, 8, 12, 20, 25]
target = 20

# Call the function to search for the target
index = linear_search(numbers, target)

if index != -1:
    print(f"Target found at index {index}")
else:
    print("Target not found")
