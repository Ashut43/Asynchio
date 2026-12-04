import asyncio
async def add1(a,b):
    return a+b
async def Greet():
    print("Welcome Bro How can I Help you")
# async def main1():
#     result=await add1(12,15)
#     return "result:{},Greeting:{}".format(result,await Greet())         
# asyncio.run(main1())

async def task1():
    print("Task 1 started")
    await asyncio.sleep(3)
    print("Task 1 completed")

async def task2():
    print("Task 2 started")
    await asyncio.sleep(2)
    print("Task 2 completed")

async def task3():
    print("Task 3 started")
    await asyncio.sleep(1)
    print("Task 3 completed")

# async def main():
#     await task1()
#     await task2()
#     await task3()


# await asyncio.gather
#Scheduled [task1,task2,task3,task4] means gather only sheduled task1,task2,task3
async def main1():
    await asyncio.gather(
    task1(),
    task2(),
    task3()
  )

# here gather is Sheduled task1,task2,task3
#1.Eventloop created
#2.Task Scheduled
#3.Eventloop run one by one Scheduled task
#4.if task has await keyword eventloop suspend the task 
#5.and event loop check in Scheduled task if any task available there,event loop run that task
#6.run all scheduled task and after that completed all task scheduled wise       
# asyncio.run(main1())




#I will show you How It works:-
#here function task1=create_task(),task2=create_task(),task3=create_task()
async def add(a,b):
    return a+b
async def Greet1():
     print("Welcome Brother")
#Here task1,task2 scheduled that same await asyncio.gather(coro1,coro2,coro3) 
#means await asyncio.gather() take argument as coro boject and return sheduled in loop Event_loop
async def main():
    task1=asyncio.create_task(add(12,15))
    task2=asyncio.create_task(Greet1())
    await task1
    await task2
asyncio.run(main()) 

# Exactly! asyncio.create_task() does two things:
# 1. Creates a Task object from a coroutine object.
# 2. Schedules that Task to run on the currently running event loop.

# import asyncio
# async def task1():
#     print("Task 1 started")
#     await asyncio.sleep(3)
#     print("Task 1 completed")
# async def task2():
#     print("Task 2 started")
#     await asyncio.sleep(2)
#     print("Task 2 completed")
# async def task3():
#     print("Task 3 started")
#     await asyncio.sleep(1)
#     print("Task 3 completed")
# async def main():
#     t1 = asyncio.create_task(task1())
#     t2 = asyncio.create_task(task2())
#     t3 = asyncio.create_task(task3())
#     await t1
#     await t2
#     await t3
# asyncio.run(main())

#-----------------------------
#-----------------------------
#-----------------------------
# asyncio.run() creates the event loop and schedules main().
# main() creates three Task objects.
# Each Task is scheduled on the event loop.
# main() reaches await t1 and suspends.
# The event loop executes the scheduled Tasks.
# When one Task encounters await asyncio.sleep(), it suspends, allowing other ready Tasks to execute.
# The event loop continues until all Tasks finish.