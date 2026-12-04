# Asyncio.Task.cancel()
import asyncio
async def task1():
    try:
        print("Task started")
        await asyncio.sleep(10)
        print("Task completed")
    except asyncio.CancelledError:
        print("Task cancelled")
        raise
async def main1():
    t1 = asyncio.create_task(task1())
    await asyncio.sleep(2)
    t1.cancel()
    await t1
asyncio.run(main1())

                        #   create_task(task1())
                        #    Task gets scheduled
                        # Task starts executing
                        # await asyncio.sleep(10)
                        #      Task suspends
                        #         t1.cancel()
                        #     Cancellation requested
                        #          CancelledError
                        #      Injected into the coroutine
                        #        Task cance

#asyncio.wait()
import asyncio

async def task01():
    await asyncio.sleep(2)
    print("Task 1 completed")

async def task02():
    await asyncio.sleep(5)
    print("Task 2 completed")

async def task03():
    await asyncio.sleep(3)
    print("Task 3 completed")

async def main():
    t1 = asyncio.create_task(task01())
    t2 = asyncio.create_task(task02())
    t3 = asyncio.create_task(task03())

    done, pending = await asyncio.wait(
        [t1, t2, t3],
        timeout=3
    )
    print("Done:", len(done))
    print("Pending:", len(pending))
asyncio.run(main())

        # 3.What happens?
       # We have three Tasks:
    # Task	Sleep duration
    # Task 1	2 seconds
    # Task 2	5 seconds
    # Task 3	3 seconds
    # We set timeout=3.
# After approximately 3 seconds:
# - Task 1 is completed.
# - Task 3 is completed.
# - Task 2 is still pending