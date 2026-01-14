import dataarray

def create_queue():
    return []

def is_full(queue, capacity):
    return len(queue) >= capacity

def add_to_queue(queue, item, capacity):
    if not is_full(queue, capacity):
        queue.append(item)
        return queue
    else:
        print("Queue is full")
        return queue

def is_empty(queue):
    if len(queue) == 0:
        return True
    else:
        return False

#def delete_from_queue(queue, cycles):
#    if not is_empty(queue):
#        for i in range (cycles):
#            queue.pop(0)
#        return queue
#    else:
#        return queue

#while True:
#    try:
#        capacity = int(input("Enter the number of processes that has to be completed: "))
#        break
#    except ValueError:
#        print ("Wrong type of data, try again: ")

queue = dataarray.array.copy()

#print ("Done! Now, type down the time needed for each process to be completed. Those Processes that will take more than 2 seconds to be completed will be moved to the end of the queue: ")

#for i in range(capacity):
#    while True:
#        try:
#            item = int(input(f"Input a queue item {i+1} / {capacity} : "))
#            add_to_queue(queue, item, capacity)
#            break
#        except ValueError:
#            print ("Wrong type of data, try again: ")

# while True:
#     try:
#         cycles = int(input("Enter the amount of numbers that you want to remove from the queue: "))
#         if cycles > capacity:
#             print ("Your amount of data you want to delete is bigger than your capacity of the queue, try again: ")
#         else:
#             break
#     except ValueError:
#         print ("Wrong type of data, try again: ")

def round_robin_queue():
    processed_time = 0
    print("<---------------------------------->")
    print("Your queue of processes: ", queue)

    while len(queue) > 0:
        print("<---------------------------------->")
        i = queue.pop(0)
        i_unprocessed = i
        print(f"Processing item: {i}")
        if i > 2:
            i -= 2
            queue.append(i)
            print(f"Process {i_unprocessed} executed for 2 seconds, remaining time: {i}, moving to the end of the queue.")
            print("Current queue: ", queue)
            processed_time += 2
            print("Processed time by this moment: ", processed_time)
        else:
            processed_time += i
            print(f"Process {i_unprocessed} completed.")
            print("Current queue: ", queue)
            print("Processed time by this moment: ", processed_time)
    print("<---------------------------------->")
    print("All processes completed.")
    print(f"Total time taken: {processed_time}")



#delete_from_queue(queue, cycles)

# if cycles != 1:
#     print(f"You removed {cycles} numbers from your queue")
# else:
#     print(f"You removed {cycles} number from your queue")

print("Your queue of processes: ", queue)
















    
