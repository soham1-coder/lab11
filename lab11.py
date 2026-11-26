# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket

async def gather_doubled(numbers):
    # Outline (write your plan here first):
    #Iterate through numbers:
    #  append a coroutine that returns num * 2 to tasks 
    #gather all tasks concurrently with asyncio.gather and return them as a list
    #
    #

    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.

    tasks = []

    for num in numbers:
        tasks.append(asyncio.sleep(0, result=num * 2))

    return list(await asyncio.gather(*tasks))


async def fastest(jobs):
    # Outline:
    #Create a list of coroutines that will sleep for the given delay and produces label as its result

    #Go through the list check as_completed which will output the first done and store the result
    #the result will be the fastest one to complete and we can simply return it
    coros = []

    for label,delay in jobs:
        coros.append(asyncio.sleep(delay, result=label))
                     
    for next_done in asyncio.as_completed(coros):
        result = await next_done
        return result


def echo_once(host, port, message):
    # Outline:
    # Open the client's connection to the server (connect a TCP socket to (host, port))
    # send the encoded message
    # receive the server's reply
    # decode the message and return it (as a string)
    
    with socket.socket() as client:
        client.connect((host,port)) #connect a TCP socket to (host, port)

        client.sendall(message.encode()) #The message gets converted to bytes
        reply = client.recv(1024) #recieve the server's message
        return reply.decode() #bytes get converted to str


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()
