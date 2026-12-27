"""Check the published snapshot, order, and public output using real closed trades."""
import json
from render import HERE,validate,render
doc=json.loads((HERE/'hands.json').read_bytes())
rows=validate(doc)
page=render(doc)
assert page.count('<details')==len(rows)
assert rows[0]['closed']==doc['through']
assert all(r['symbol'] in page for r in rows)
assert all(x not in page for x in ('127.0.0.1','localhost','/home/','<script','/api/','@','http:'))
print(len(rows),'completed trades. Public snapshot verified.')
