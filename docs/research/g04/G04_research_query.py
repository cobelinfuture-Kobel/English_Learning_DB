"""Read-only G04 research database inspection. Never a teaching admission API."""
import argparse, json, sqlite3
from pathlib import Path

def query(db, action, value=None):
    with sqlite3.connect(Path(db).resolve().as_uri()+'?mode=ro', uri=True) as c:
        c.row_factory=sqlite3.Row
        c.execute('PRAGMA query_only=ON')
        if action=='node':
            row=c.execute('SELECT * FROM node WHERE id=?',(value,)).fetchone()
            if row is None: raise KeyError(value)
            return {'node':dict(row),'sources':[dict(x) for x in c.execute('SELECT * FROM source_trace WHERE node_id=? ORDER BY source_id',(value,))], 'relations':[dict(x) for x in c.execute('SELECT * FROM relation WHERE from_node=? OR to_node=? ORDER BY id',(value,value))], 'supports':[dict(x) for x in c.execute('SELECT * FROM reuse_support WHERE node_id=? ORDER BY ordinal',(value,))]}
        if action=='source':
            row=c.execute('SELECT * FROM source WHERE id=?',(value,)).fetchone()
            if row is None: raise KeyError(value)
            return {'source':dict(row),'nodes':[dict(x) for x in c.execute('SELECT * FROM source_trace WHERE source_id=? ORDER BY node_id',(value,))]}
        if action=='search':
            q='%'+value+'%'
            return [dict(x) for x in c.execute('SELECT * FROM research_node_catalog WHERE form LIKE ? OR meaning_use LIKE ? OR boundary LIKE ? ORDER BY id LIMIT 100',(q,q,q))]
        if action=='holds': return [dict(x) for x in c.execute('SELECT * FROM deployment_holds ORDER BY id')]
        if action=='stats': return {t:c.execute('SELECT count(*) FROM '+t).fetchone()[0] for t in ('source','node','node_source','relation','spiral','supplement','provenance','lexical_reference')}
        raise ValueError(action)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('db'); p.add_argument('action',choices=['node','source','search','holds','stats']); p.add_argument('value',nargs='?'); a=p.parse_args()
    if a.action in ('node','source','search') and a.value is None: p.error('value required')
    print(json.dumps(query(a.db,a.action,a.value),ensure_ascii=False,indent=2))
