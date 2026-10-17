# 
# Python Problem Solver
# Week 16 Example 3: API
#

import json, urllib.request

#This free API key gives you restricted access to some of the data using the thesportsdb.com API
API_Key = "123"

name = input("Enter a player's name:").title()
name = name.replace(' ', '_')

url = "https://www.thesportsdb.com/api/v1/json/" + API_Key + "/searchplayers.php?p=" + name

response = urllib.request.urlopen(url)
result = json.loads(response.read())

for i in range(0, len(result["player"])):
  print(result["player"][i]["strPlayer"] + " - " + result["player"][i]["strTeam"])

