import json5
from pathlib import Path
from sys import argv
from shared_functions import import_course

folder = Path('./courses/')
courses = [f.name.replace('.json5', '') for f in folder.iterdir() if f.is_file()]
courses.remove('destinations')
courses.remove('checkpoints')
print(f'Available courses: {', '.join(courses)}')

if len(argv) > 1:
    course_path = argv[1]
else:
    course_path = input('Course: ')
with open(f'courses/{course_path}.json5') as file:
    course = json5.load(file)

with open('courses/checkpoints.json5', 'r') as file:
    all_checkpoints = json5.load(file)

all_checkpoints = [checkpoint['id'] for checkpoint in all_checkpoints]

for checkpoint in course['checkpoints']:
    if checkpoint['id'] not in all_checkpoints:
        print(f'{checkpoint["id"]} is an invalid checkpoint.')
        quit()

print('All checkpoints successfully validated.')