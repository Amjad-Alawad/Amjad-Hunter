import asyncio
import sys
from pathlib import Path

import httpx

sys.path.insert(0, str(Path(__file__).parents[1]))
from engine import check, variants


async def main():
    def handler(r):
        if r.url.host == "gitlab.com":
            return httpx.Response(200)  # finds everyone: must not be trusted
        return httpx.Response(200 if r.url.path.strip("/") == "amjad" else 404)

    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as c:
        assert (await check(c, "GitHub", "amjad"))[1] == "found"
        assert (await check(c, "GitHub", "nobody"))[1] == "missing"
        assert (await check(c, "GitLab", "amjad"))[1] == "unknown"
    assert "amjad.alawad" in variants("Amjad Alawad")
    print("OK")


asyncio.run(main())
