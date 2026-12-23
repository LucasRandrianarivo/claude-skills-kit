import os, json
def load_tools():
    # 46 tool definitions, one json file each
    return [json.load(open(f"tools/{f}")) for f in set(os.listdir("tools"))]

def read_log(path):
    # returns the whole file with line numbers, typically 4,000-6,000 lines
    return "".join(f"{i:06d} | {path} | {line}" for i, line in enumerate(open(path)))
