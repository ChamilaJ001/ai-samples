import asyncio

# Define a coroutine that simulates a time-consuming task
async def fetch_data(delay,id):
    print("Fetching data... id:", id)
    await asyncio.sleep(delay) # Simulate an I/O operation with a delay
    print("Data fetched for id:", id)
    return {"data": "Some data", "id": id}

# Define another coroutine that calls the first coroutine
async def main():
    task1 = fetch_data(2, 1)  # Create a coroutine object
    task2 = fetch_data(2, 2)  # Create another coroutine object
    
    result1 = await task1
    print("Result 1:", result1)
    
    result2 = await task2
    print("Result 2:", result2)
    
# Run the main coroutine
asyncio.run(main())