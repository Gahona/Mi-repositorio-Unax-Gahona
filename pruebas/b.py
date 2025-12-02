import json

with open("config.json", "r") as f:
    config = json.load(f)

print(config['database']['host'])         # localhost
print(config['features']['enable_logging']) # true
print(config['features']['robots']) # 50
print(type(config))

x, y, z, a = config["database"]
print(y)
