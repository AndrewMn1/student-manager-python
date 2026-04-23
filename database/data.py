import json
import os

BASE_DIR = os.path.dirname(__file__) #directory
FILE_PATH = os.path.join(BASE_DIR, 'students.json')

def load_students():
    try:
        with open(FILE_PATH, 'r') as file:
            return json.load(file)
    except (FileNotFoundError , ValueError):
        return []

def save_students(students):
    with open (FILE_PATH, 'w') as file:
        json.dump(students, file, indent=4)
