import asyncio
import aiohttp
import time


POST_URL = 'https://jsonplaceholder.typicode.com/posts/10'
POST_USERS = 'https://jsonplaceholder.typicode.com/users/10'
POST_COMMENTS = 'https://jsonplaceholder.typicode.com/comments/10'

# Fetch data from the server.
async def fetch_post():

    async with aiohttp.ClientSession() as session:
        async with session.get(POST_URL) as response:

            '''fetched data is converted into the text...'''
            text = await response.json()
            return  text['title']


async def fetch_users():

    async with aiohttp.ClientSession() as session:
        async with session.get(POST_USERS) as response:

            '''fetched data is converted into the text...'''
            text = await response.json()
            return  text['username']


async def fetch_comment():

    async with aiohttp.ClientSession() as session:
        async with session.get(POST_COMMENTS) as response:

            '''fetched data is converted into the text...'''
            text = await response.json()
            return  text['email']


async def main():
    start_tm = time.time()
    start_tm_acc = time.perf_counter()

    results = await asyncio.gather(
        fetch_post(),
        fetch_users(),
        fetch_comment()
    )

    print("\n---Results---")
    print(results)

    end_tm = time.time()
    end_tm_acc = time.perf_counter()
    print("\nTotal time: ", end_tm-start_tm)
    print("\nAcc. Total time: ", end_tm_acc-start_tm_acc)

if __name__ == '__main__':
    asyncio.run(main())