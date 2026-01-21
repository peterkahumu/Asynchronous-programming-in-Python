import asyncio

# async def fetch_data(delay : float):
#     print("Fetching data ....")
#     await asyncio.sleep(delay)
#     print ("Data Fetched")
#     return {
#         "data": "Some data"
#     }

async def fetch_data(delay : float, id : int | float) -> dict[str, str]:
    print(f"Fetching data for id: {id}")
    await asyncio.sleep(delay)
    return {
        "id": id,
        "data": f"Some sample data for coroutine {id}"
    }

async def main_coroutines():
    print("Start of the main  coroutine")
    task = fetch_data(2, 2)
    task2  = fetch_data(2, 1)

    result1 = await task
    print(f"Received the result: {result1}")
    print("End of main coroutine")
    result2 = await task2
    print(f"Received the result: {result2}")
    print("End of main coroutine")

shared_resource = 10
async def modify_shared_coroutine():
    global shared_resource
    lock = asyncio.Lock()
    async with lock:
        # critical section executes
        print("Modifying a shared resource...")
        print("Original resource: ", shared_resource)
        shared_resource += 1
        await asyncio.sleep(1)
        print("Shared resource updated to... ", shared_resource)
        # critical section ends here. 

async def main_tasks():
    print("Starting main_tasks...")
    # behaviors of tasks: they are scheduled immediately on the event loop
    task1 = asyncio.create_task(fetch_data(2, 1))
    task2 = asyncio.create_task(fetch_data(3, 2))
    task3 = asyncio.create_task(fetch_data(1, 3)) # shorter delay to show out-of-order completion
    
    print("Tasks created and running...")

    # Validate that tasks are running concurrently
    result1 = await task1
    print(f"Result 1: {result1}")
    
    result2 = await task2
    print(f"Result 2: {result2}")

    result3 = await task3
    print(f"Result 3: {result3}")
    
    print("All tasks completed.")

async def simulate_resource_modification():
    await asyncio.gather(*(modify_shared_coroutine() for _ in range(5)))

async def main_gather_tasks():
    # run the coroutines concurrently.
    print("Gathering tasks using Gather method from Asyncio...")
    results = await asyncio.gather(fetch_data(2,1), fetch_data(3,2), fetch_data(1,3))
    
    for result in results:
        print (result)

async def main_task_group():
    tasks = []
    async with asyncio.TaskGroup() as tg:
        for i, sleep_time in enumerate([3, 1, 2], start=1):
            task = tg.create_task(fetch_data(sleep_time, i))
            tasks.append(task)
    results = [task.result() for task in tasks]

    print(results)

if __name__ == "__main__":
    # asyncio.run(main_tasks())
    # print("Proceeding to the sequential version of the program...")
    # asyncio.run(main_coroutines())
    # print('gathering data from asyncio coroutines')
    # asyncio.run(main_gather_tasks())
    # print("Using task Group to handle exceptions in a better manner: ")
    # asyncio.run(main_task_group())
    asyncio.run(simulate_resource_modification())