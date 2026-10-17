# 
# Python Problem Solver
# Week 16 Problem 2: API - FBI Wanted
#
import json
import urllib.parse
import urllib.request

params = urllib.parse.urlencode({"page": 1})
url = "https://api.fbi.gov/wanted/v1/list?" + params
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

with urllib.request.urlopen(req, timeout=10) as resp:
    data = json.loads(resp.read().decode("utf-8"))

print("Total on list:", data["total"])
for person in data["items"][:10]:
    print("-", person["title"])
    print("   Reward: ", person.get("reward_text") or "none listed")
    print("   Offices:", ", ".join(person.get("field_offices") or []))
    print("   More:   ", person.get("url"))
