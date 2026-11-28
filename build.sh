#!/bin/sh
# Rebuild index.html after editing build_data.py
python3 build_data.py && python3 -c "import json;d=json.load(open('data.json'));open('index.html','w').write(open('template.html').read().replace('__DATA__',json.dumps(d,separators=(',',':'))))"
