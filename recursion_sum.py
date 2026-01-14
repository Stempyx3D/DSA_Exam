array = [1,5,5,2,7,4,3,2,7,2,3,6,4,0,2,8,4]

def recursion_sum(array, index=0):
    if index >= len(array):
        return 0
    else:
        return array[index] + recursion_sum(array, index + 1)

if __name__ == "__main__":
    print(recursion_sum(array))
