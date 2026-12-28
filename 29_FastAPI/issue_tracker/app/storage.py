from pathlib import Path
import json


DATA_DIR = Path("data")
DATA_File = DATA_DIR / "issue.json"

def load_data():
    if DATA_File.exists():
        with open(DATA_File,"r") as f:
           content = f.read()
           if content.strip():
               return json.loads(content)
    return []

def save_data(data):
    DATA_DIR.mkdir(parents=True,exist_ok=True) # create dir if not exist
    with open(DATA_File,"w") as f:
        json.dump(data,f,indent=2)
