import asyncio
import re
import secrets

import httpx

from sites import SITES

USERNAME = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9._-]{0,38}[A-Za-z0-9])?$")


def fill(value, username):
    if isinstance(value, str):
        return value.replace("{}", username)
    if isinstance(value, dict):
        return {k: fill(v, username) for k, v in value.items()}
    return value


def as_list(value):
    return value if isinstance(value, list) else [value]


async def probe(client, site, username):
    """Returns 'found', 'missing' or 'unknown' (blocked, rate limited, error)."""
    rule = SITES[site]
    if "regexCheck" in rule and not re.search(rule["regexCheck"], username):
        return "missing"
    kinds = as_list(rule["errorType"])
    method = rule.get("request_method", "GET")
    body = fill(rule.get("request_payload"), username)
    try:
        r = await client.request(method, fill(rule.get("urlProbe", rule["url"]), username),
                                 headers=rule.get("headers"), json=body,
                                 follow_redirects="response_url" not in kinds)
    except Exception:
        return "unknown"
    if r.status_code in (403, 429) or r.status_code >= 500:
        return "unknown"
    if "message" in kinds and any(m in r.text for m in as_list(rule.get("errorMsg", []))):
        return "missing"
    if "status_code" in kinds and (r.status_code in as_list(rule.get("errorCode", []))
                                   or not r.is_success):
        return "missing"
    if "response_url" in kinds and not r.is_success:
        return "missing"
    return "found" if r.is_success else "unknown"


async def check(client, site, username):
    state = await probe(client, site, username)
    if state == "found":
        # Confirm twice: still there, and a random name is NOT there.
        fake = "zz" + secrets.token_hex(6)
        control = await probe(client, site, fake)
        if control != "missing" or await probe(client, site, username) != "found":
            state = "unknown"
    return site, state, fill(SITES[site]["url"], username)


MANUAL = {
    "Instagram": "https://www.instagram.com/{}/",
    "TikTok": "https://www.tiktok.com/@{}",
    "Facebook": "https://www.facebook.com/{}",
    "X / Twitter": "https://x.com/{}",
    "Snapchat": "https://www.snapchat.com/add/{}",
}


def manual_links(username):
    """Big sites that block or confuse automated checks: open these yourself."""
    return {name: url.format(username) for name, url in MANUAL.items()}


async def hunt(client, username, on_result=lambda *a: None, limit=40):
    gate = asyncio.Semaphore(limit)

    async def one(site):
        async with gate:
            result = await check(client, site, username)
        on_result(*result)
        return result

    return await asyncio.gather(*(one(s) for s in SITES))


def variants(name):
    parts = [p for p in re.split(r"[\s._-]+", name.lower()) if p]
    joined = [sep.join(parts) for sep in ("", ".", "_", "-")]
    joined += [joined[0] + s for s in ("1", "_dev", "official")]
    return [v for v in dict.fromkeys(joined) if USERNAME.match(v)]
