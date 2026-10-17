# 
# Python Problem Solver
# Week 16 Problem 2: API - Airport weather
#

import json
import urllib.parse
import urllib.request

station = input("ICAO airport code (e.g. YSSY, KJFK): ").strip().upper()
url = "https://aviationweather.gov/api/data/metar?ids=" + station + "&format=json" 

with urllib.request.urlopen(url, timeout=10) as resp:
    body = resp.read().decode("utf-8")

if not body.strip():
    print("No report found for", station)
else:
    m = json.loads(body)[0]       # the API returns a list of reports
    print("Station:   ", m.get("name"))
    print("Time:      ", m.get("reportTime"))
    print("Temp/Dew:  ", m.get("temp"), "/", m.get("dewp"), "°C")
    print("Wind:      ", m.get("wdir"), "° at", m.get("wspd"), "kt")
    print("Visibility:", m.get("visib"))
    print("Raw METAR: ", m.get("rawOb"))
