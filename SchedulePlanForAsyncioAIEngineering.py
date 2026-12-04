# Concept	           Priority	         Why it matters in AI Engineering
# async / await	       Critical	          Writing asynchronous AI services
# Coroutine objects	   Critical	          Understanding asynchronous execution
# Event Loop	       Critical	          Understanding how concurrency works
# asyncio.run()	         High	          Running asynchronous applications
# asyncio.create_task()	Critical	      Running independent operations
# asyncio.gather()	    Critical	           Calling multiple LLM/API requests concurrently
# asyncio.Semaphore()	Critical	       Limiting concurrent API requests
# asyncio.Queue()	      High	           Managing AI processing pipelines
# asyncio.wait_for()	  High	           Handling API timeouts
# asyncio.wait()	     Medium	           Managing multiple task completions
# asyncio.as_completed()  High	           Processing results as soon as they arrive
# Task cancellation	      High	           Managing failed or unnecessary AI requests
# 2. Where will you use these in AI Engineering?
# Example 1: Multiple LLM API requests
# Suppose you want to send three different prompts to an LLM API.
# Without concurrency
# Request 1 → Wait → Request 2 → Wait → Request 3
# With asyncio.gather()
# Request 1
# Request 2
# Request 3
# All requests make progress concurrently
# Example 2: RAG application
# Imagine a user asks a question in your RAG application.
# You might need to:
# - Generate embeddings.
# - Search a vector database.
# - Retrieve document metadata.
# - Call an LLM.
# Async programming can help overlap independent I/O operations and improve response time.
# Example 3: AI chatbot serving multiple users
# Imagine 100 users send requests to your chatbot.
# asyncio.Semaphore() can limit how many API requests are active simultaneously, helping control concurrency and avoid overwhelming external services.
# 3. What should you learn next?
# I recommend following this sequence:
# AI Engineering asyncio roadmap
# 1. Concurrency fundamentals
#    async, await, Event Loop, Coroutine, Task
#    Current learning
# 2. Task management
#    create_task(), gather(), wait(), as_completed()
# 3. Production reliability
#    Semaphore, wait_for, cancellation, exception handling
# 4. Async data processing
#    Queue, producers, consumers, worker patterns
# 5. Practical AI projects
#    Concurrent LLM calls, async embeddings, RAG and FastAPI
# 4. What can you skip initially?
# You don't need to spend much time on:
# - Custom event loop implementations.
# - Low-level Future internals.
# - Event loop policies.
# - Advanced event loop debugging.
# - Writing your own asynchronous networking framework.
# Learn these later if you work on infrastructure or performance engineering.
# My recommendation
# Since you're interested in AI Engineering and already learning Python asynchronous programming, don't stop at theoretical asyncio.
# Build this project after learning the fundamentals:
# Async AI API Aggregator
# - Send requests to multiple AI APIs concurrently.
# - Collect their responses.
# - Handle timeouts.
# - Limit concurrent requests.
# - Handle failed requests.
# - Combine the results into one response.
# This will teach you asyncio in a real AI Engineering context.
# Next, I recommend learning asyncio.Semaphore(), because controlling concurrent LLM API requests is an important production skill.

