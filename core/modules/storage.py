import json, copy
from core.modules import config

# store tasks
tasks = []
undo_stack = []


def save_data_in_json(data):
    with open(config.file_path, 'w') as file:
        json.dump(data, file, indent=4)


def load_data_from_json():
    global tasks
    try:
        with open(config.file_path, 'r') as file:
            data = file.read().strip()

            if data:   # file empty check
                tasks = json.loads(data)

    except FileNotFoundError:
        save_data_in_json(tasks)

    except json.JSONDecodeError:
        save_data_in_json(tasks)


load_data_from_json()
undo_stack.append(copy.deepcopy(tasks))