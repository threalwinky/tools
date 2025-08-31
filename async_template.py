#!/usr/bin/env python3
import asyncio
import aiohttp
import sys

#==================================#
#              Config              #
#==================================#

URL_LOCAL  = "http://127.0.0.1:5000"
URL_REMOTE = "http://example.com"

if len(sys.argv) > 1 and sys.argv[1].lower() == "remote":
    MODE = "remote"
    URL  = URL_REMOTE
else:
    MODE = "local"
    URL  = URL_LOCAL

#==================================#
#            Solve Flow            #
#==================================#

async def foo(session):
    async with session.get(URL + "/foo") as r:
        text = await r.text()
        print("[foo]", r.status, text[:200])
        return text

async def bar(session):
    async with session.get(URL + "/bar") as r:
        text = await r.text()
        print("[bar]", r.status, text[:200])
        return text

async def ok(session):
    async with session.get(URL + "/ok") as r:
        text = await r.text()
        print("[ok]", r.status, text[:200])
        return text

#==================================#
#               Main               #
#==================================#

async def main():
    print(f"[*] Running in {MODE.upper()} mode → {URL}")
    async with aiohttp.ClientSession() as session:
        # foo first
        await foo(session)
        # then run bar + ok in parallel
        results = await asyncio.gather(
            bar(session),
            ok(session)
        )
        return results

if __name__ == "__main__":
    asyncio.run(main())
