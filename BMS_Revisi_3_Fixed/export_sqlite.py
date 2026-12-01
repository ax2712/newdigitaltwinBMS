#!/usr/bin/env python3
"""Convert an SI-BMS V4 JSON export to a new local relational SQLite database.
No server or third-party dependencies. Existing database files are not overwritten.
Usage: python export_sqlite.py SI-BMS-V4-database.json hasil.sqlite
"""
import argparse, json, sqlite3
from pathlib import Path

SCHEMA = '''
PRAGMA foreign_keys=ON;
CREATE TABLE metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE bridge (id TEXT PRIMARY KEY, number TEXT, name TEXT, inventory_json TEXT NOT NULL);
CREATE TABLE element (id TEXT PRIMARY KEY, bridge_id TEXT NOT NULL REFERENCES bridge(id), station TEXT, kind TEXT, label TEXT, classification TEXT, active INTEGER CHECK(active IN (0,1)), payload_json TEXT NOT NULL);
CREATE TABLE finding (bridge_id TEXT NOT NULL REFERENCES bridge(id), id TEXT NOT NULL, element_id TEXT REFERENCES element(id), original_element_id TEXT, inspection_date TEXT, damage_code TEXT, nk INTEGER, payload_json TEXT NOT NULL, PRIMARY KEY(bridge_id,id));
CREATE TABLE snapshot (id TEXT PRIMARY KEY, bridge_id TEXT NOT NULL REFERENCES bridge(id), element_id TEXT NOT NULL REFERENCES element(id), inspection_date TEXT NOT NULL, recorded_at TEXT, observation TEXT, max_nk INTEGER, payload_json TEXT NOT NULL);
CREATE TABLE snapshot_finding (snapshot_id TEXT NOT NULL REFERENCES snapshot(id), item_no INTEGER NOT NULL, original_defect_id TEXT, damage_code TEXT, nk INTEGER, payload_json TEXT NOT NULL, PRIMARY KEY(snapshot_id,item_no));
CREATE INDEX idx_element_bridge ON element(bridge_id,active);
CREATE INDEX idx_finding_element ON finding(element_id);
CREATE INDEX idx_snapshot_element ON snapshot(element_id,inspection_date);
'''

def convert(src, dest):
    data=json.loads(Path(src).read_text(encoding='utf-8-sig'))
    if data.get('schemaVersion')!=4: raise ValueError('File bukan ekspor SI-BMS V4')
    path=Path(dest)
    # Exclusive create, then SQLite opens the new file.
    with path.open('xb'): pass
    con=sqlite3.connect(path)
    j=lambda obj:json.dumps(obj,ensure_ascii=False,separators=(',',':'))
    try:
        con.executescript(SCHEMA)
        with con:
            con.executemany('INSERT INTO metadata VALUES (?,?)', [('schema_version','4'),('exported_at',str(data.get('exportedAt','')))])
            for b in data['bridges']:
                payload={k:v for k,v in b.items() if k not in ('defects','elementDB')}
                con.execute('INSERT INTO bridge VALUES (?,?,?,?)',(b['id'],str(b.get('noJembatan','')),b.get('namaJembatan'),j(payload)))
            owners={}
            for e in data['elements']:
                owners[e['id']]=e['bridgeId']
                con.execute('INSERT INTO element VALUES (?,?,?,?,?,?,?,?)',(e['id'],e['bridgeId'],e.get('station'),e.get('kind'),e.get('label'),e.get('classification'),int(bool(e.get('active'))),j(e)))
            for f in data['findings']:
                orig=f.get('elementId'); eid=orig if owners.get(orig)==f['bridgeId'] else None
                nk=sum(int(f.get(k,0) or 0) for k in ('S','R','K','F','P'))
                con.execute('INSERT INTO finding VALUES (?,?,?,?,?,?,?,?)',(f['bridgeId'],f['id'],eid,orig,f.get('inspectionDate'),f.get('damageCode'),nk,j(f)))
            for s in data['snapshots']:
                if owners.get(s['elementId'])!=s['bridgeId']: raise ValueError('Snapshot memiliki relasi elemen yang tidak valid')
                con.execute('INSERT INTO snapshot VALUES (?,?,?,?,?,?,?,?)',(s['id'],s['bridgeId'],s['elementId'],s['date'],s.get('recordedAt'),s.get('observation'),s.get('maxNK'),j(s)))
                for i,f in enumerate(s['findings'],1):
                    con.execute('INSERT INTO snapshot_finding VALUES (?,?,?,?,?,?)',(s['id'],i,f.get('defectId'),f.get('damageCode'),f.get('nk'),j(f)))
        assert not list(con.execute('PRAGMA foreign_key_check'))
        for table in ('bridge','element','finding','snapshot','snapshot_finding'):
            print(f'{table}: {con.execute("SELECT COUNT(*) FROM "+table).fetchone()[0]}')
    except Exception:
        con.close();path.unlink(missing_ok=True);raise
    finally: con.close()

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source_json');parser.add_argument('destination_sqlite');args=parser.parse_args()
    convert(args.source_json,args.destination_sqlite)
