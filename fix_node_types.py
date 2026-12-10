import json

path = r"C:\clan-site-v3\tsconfig.json"
with open(path, "r", encoding="utf-8") as f:
    config = json.load(f)

if "types" in config["compilerOptions"]:
    types = config["compilerOptions"]["types"]
    if "node" in types:
        types.remove("node")
        config["compilerOptions"]["types"] = types
        with open(path, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2)
        print("Removed 'node' from types")
    else:
        print("'node' not in types")
else:
    print("No 'types' field found")