import json

DEFAULT_CONFIG_PATH = "config.json"

def load_config(config_path=DEFAULT_CONFIG_PATH):
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_config(config, config_path=DEFAULT_CONFIG_PATH):
    with open(config_path, 'w') as f:
        json.dump(config, f, indent=4)
