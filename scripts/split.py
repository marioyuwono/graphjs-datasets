import json
import os
from pathlib import Path, WindowsPath
from pprint import pprint

# Input file path
input_file = 'titles.json'  # Replace with your actual file name

# Ensure output directory exists
output_dir = 'posts'
os.makedirs(output_dir, exist_ok=True)

authors = {
    'Hanz Osborne': '0f278e52-d6e7-45f8-be0e-042f5a9ca252',
    'Nina Castafiore': '89df04a1-eddc-45e6-b767-7e40604ad62f',
}

categories = {
	'review': '79656c66-2a70-44c1-a5a2-12c25ea424d0',
	'experimental': '8e9625fe-14d8-4763-99dd-b656f939e35f',
	'technical':'a619d950-2bea-4ea8-ab0e-c5e579766a8c',
	'educational':'b45ff6c0-e2fa-410d-bf1c-99e100310d3b',
	'case':'b4c02889-4ae0-4efb-991d-8048be039182'
}

def main():
    title_files = load_titles()
    pprint(title_files)
    for category_name, file_path in title_files.items():
        run(category_name, file_path)

def load_titles():

    folder_path = Path('titles')
    files = {}

    for file_path in folder_path.iterdir():
        if file_path.is_file():
            files[str(file_path.stem)] = file_path
    return files

def run(category_name:str, input_file:WindowsPath):
    print(category_name)
    category = categories[category_name]
    content = input_file.read_text(encoding='utf-8')

    # Process each non-empty line
    for line in content.splitlines():
        line = line.strip()
        if not line:
            continue  # Skip empty lines

        try:
            obj = json.loads(line)
            slug = obj.get('slug')
            author = obj.get('author')
            if isinstance(slug, dict):
                slug = slug['current']
            else:
                obj['slug'] = {
                    "current": slug
                }
            if not isinstance(author, dict):
                obj['author'] = {
                    "_type": "reference",
                    "_ref": authors[author]
                }
            obj['categories'] = [{
                "_ref": category,
                "_type": "reference",
            }]
            # pprint(obj)
            # break
            if slug:
                output_path = os.path.join(output_dir, f'{slug}.ndjson')
                with open(output_path, 'w', encoding='utf-8') as out_file:
                    out_file.write(json.dumps(obj) + '\n')
                input_file.write_text('')
            else:
                print("Missing 'slug' in line:", line)
        except json.JSONDecodeError as e:
            print("Invalid JSON:", line)

__name__ == '__main__' and main()
