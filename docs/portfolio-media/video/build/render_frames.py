# renders every call log in a folder to .raw (128 x 64 bytes, one level per pixel), with Weft's Cairo replay
import json, sys, glob
sys.path.insert(0, sys.argv[2] if len(sys.argv) > 2 else '/weft/tools/norns-harness')
import render_cairo
d = sys.argv[1]
for p in sorted(glob.glob(d + '/*.calls.json')):
    rows = render_cairo.render(json.load(open(p)))
    open(p.replace('.calls.json', '.raw'), 'wb').write(bytes(v for r in rows for v in r))
print('rendered')
