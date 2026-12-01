import asyncio

async def featch_data(id, delay):
    print("Fetching data... id:", id)
    await asyncio.sleep(delay)  # Simulate an I/O operation with a delay
    print("Data fetched for id:", id)
    return {"data": "Some data", "id": id}


async def main():
    # Run coroutines concurrently and gather their return values
    results = await asyncio.gather(featch_data(1, 2), featch_data(2, 1), featch_data(3, 3))
    
    # Process the results
    for result in results:
        print(result)
    
    
asyncio.run(main())