import asyncio

async def featch_data(id, delay):
    print("Fetching data... id:", id)
    await asyncio.sleep(delay)  # Simulate an I/O operation with a delay
    print("Data fetched for id:", id)
    return {"data": "Some data", "id": id}

async def main():
    # Create tasks for running coroutines concurrently
    task1 = asyncio.create_task(featch_data(1,2))
    task2 = asyncio.create_task(featch_data(2,3))
    task3 = asyncio.create_task(featch_data(3,1))
    
    result1 = await task1
    result2 = await task2
    result3 = await task3
    
    print(result1)
    print(result2)
    print(result3)
    

asyncio.run(main())