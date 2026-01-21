import os
import json
from pathlib import Path
from platformdirs import user_config_dir

APP_NAME = "redeploy"
CONFIG_DIR = Path(user_config_dir(APP_NAME))
CONFIG_FILE = CONFIG_DIR / "config.json"

def get_config_path():
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    return CONFIG_FILE

def load_config():
    path = get_config_path()
    if not path.exists():
        return {"deployments": {}}
    try:
        with open(path, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {"deployments": {}}

def save_config(config):
    path = get_config_path()
    with open(path, "w") as f:
        json.dump(config, f, indent=4)

def get_deployment(name):
    config = load_config()
    return config.get("deployments", {}).get(name)

def list_deployments():
    config = load_config()
    return list(config.get("deployments", {}).keys())

def remove_deployment(name):
    config = load_config()
    if name in config.get("deployments", {}):
        del config["deployments"][name]
        save_config(config)
        return True
    return False

def update_deployment(name, data):
    config = load_config()
    if "deployments" not in config:
        config["deployments"] = {}
    config["deployments"][name] = data
    save_config(config)
