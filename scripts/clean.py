import sys
from json import dump, load


filename = sys.argv[1]
with open(filename) as f:
	content = load(f)
target = filename.replace('.json', '.ndjson')
with open(target, 'w') as f:
	dump(content, f)
