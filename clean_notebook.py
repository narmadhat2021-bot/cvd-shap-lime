"""Remove outputs and any cell that lists your Google Drive files, so a notebook is safe to publish.
Usage:  python tools/clean_notebook.py notebooks/01_Data_Preprocessing.ipynb [more.ipynb ...]
"""
import json, sys
for f in sys.argv[1:]:
    nb = json.load(open(f))
    keep = []
    for c in nb['cells']:
        s = ''.join(c['source'])
        if c['cell_type'] == 'code' and 'os.listdir' in s and 'drive' in s.lower():
            continue                      # drops cells that print Drive file names
        if c['cell_type'] == 'code':
            c['outputs'] = []; c['execution_count'] = None
        keep.append(c)
    nb['cells'] = keep
    nb.get('metadata', {}).pop('widgets', None)
    json.dump(nb, open(f, 'w'), indent=1)
    print('cleaned', f)
