import requests
who = input("What pokemon do you choose? ")
pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/"+ who ).json()

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer
print(pokemon["name"])
print(pokemon["abilities"][0]["ability"]["name"])
print(pokemon["abilities"][1]["ability"]["name"])
print(pokemon["height"])
print(pokemon["order"])
print(pokemon["weight"])
