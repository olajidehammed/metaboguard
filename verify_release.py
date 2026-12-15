from pathlib import Path
import hashlib, csv, json
root=Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
entries=(root/'SHA256SUMS.txt').read_text().splitlines()
for line in entries:
    expected, name=line.split('  ',1)
    assert sha(root/name)==expected, name
cfg=json.loads((root/'model.json').read_text())
r=root/'reproducibility'
assert cfg['source_model_sha256']==sha(r/'metaboguard_milestone04/baseline_models.json')
assert cfg['protocol_sha256']==sha(r/'metaboguard_milestone08/locked_protocol.json')
with (r/'recovery_audit/numeric_comparisons.csv').open() as f: rows=list(csv.DictReader(f))
assert len(rows)==440
assert all(abs(float(x['actual'])-float(x['recorded']))<=float(x['tolerance']) and x['passed']=='True' for x in rows)
print(f'PASS | {len(entries)} checksums, model/protocol links, 440 comparison ledger entries')
