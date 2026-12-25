"""Render the public roadmap. Only explicit initialization may create a post."""
import json
import os
import re
import time
from urllib.request import HTTPRedirectHandler, Request, build_opener

REPO = "Sentralis-Labs/Lumenburrow-Foundry"
ISSUE = 1325
LINK = f"https://github.com/{REPO}/issues/{ISSUE}"


ROADMAP = f"https://api.github.com/repos/{REPO}/issues/{ISSUE}"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def request(url, method="GET", payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = Request(url, data=data, method=method,
                  headers={"User-Agent": "Foundry-Planning", "Content-Type": "application/json"})
    reading = method == "GET" and url == ROADMAP
    token = os.environ.get("ROADMAP_READ_TOKEN") if reading else None
    if token:
        req.add_unredirected_header("Authorization", "Bearer " + token)
    attempts = 3 if reading else 1
    for attempt in range(attempts):
        try:
            with build_opener(NoRedirect).open(req, timeout=20) as response:
                return json.load(response)
        except Exception:
            # Do not log request URLs, credentials, response bodies or exceptions.
            if attempt + 1 == attempts:
                raise SystemExit(f"{method} failed. Check configuration and delivery before retrying.") from None
            time.sleep(2 ** attempt)


def render(issue):
    if issue.get("html_url") != LINK or "pull_request" in issue:
        raise ValueError("Unexpected roadmap")
    heading, _, body = (issue.get("body") or "").strip().replace("\r\n", "\n").partition("\n")
    if heading != "**Lumenburrow Foundry | Game asset library**":
        raise ValueError("Unexpected heading")
    body = re.sub(r"^- (\[[ xX]\]) ", r"\1 ", body, flags=re.M).strip()
    if not re.search(r"^\[[ xX]\] \d+ ", body, re.M) or len(body.encode("utf-16-le")) > 8192:
        raise ValueError("Missing checklist or description too long")
    return {"allowed_mentions": {"parse": []}, "embeds": [
        {"title": heading[2:-2], "url": LINK, "description": body}
    ]}


def sync(env, send=request):
    hook = env.get("PLANNING_HOOK", "").strip()
    message = env.get("PLANNING_MESSAGE", "").strip()
    create = env.get("MODE") == "initialize"
    if not hook and not create and env.get("GITHUB_EVENT_NAME") == "issues":
        return
    match = re.fullmatch(r"https://(?:(?:ptb|canary)\.)?discord\.com/api/webhooks/(\d{17,20})/([A-Za-z0-9._-]+)", hook)
    if not match:
        raise SystemExit("Configure the planning webhook secret")
    if create:
        if env.get("GITHUB_EVENT_NAME") != "workflow_dispatch" or message or env.get("GITHUB_RUN_ATTEMPT") != "1":
            raise SystemExit("Initialization requires a fresh manual run and no saved message")
    elif not re.fullmatch(r"\d{17,20}", message):
        raise SystemExit("Configure the existing message ID before updating")
    payload = render(send(ROADMAP))
    base = "https://discord.com/api/v10/webhooks/" + "/".join(match.groups())
    result = send(base + ("?wait=true" if create else "/messages/" + message),
                  "POST" if create else "PATCH", payload)
    if not result.get("id") or (not create and result["id"] != message):
        raise SystemExit("Delivery unconfirmed. Check the channel before retrying.")
    print("Planning post confirmed.")


if __name__ == "__main__":
    sync(os.environ)
