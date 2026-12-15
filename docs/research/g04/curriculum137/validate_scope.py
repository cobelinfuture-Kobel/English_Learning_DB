"""MR137 deterministic read-only structural validator. Not semantic approval.
Run with the exact frozen App02 ZIP, MR134 contract, and MR137 JSON.
"""
import argparse, collections, hashlib, json, pathlib, sqlite3, tempfile, zipfile
def main():
    p=argparse.ArgumentParser()
    p.add_argument("archive"); p.add_argument("mr134"); p.add_argument("mr137")
    args=p.parse_args()
    contract=json.loads(pathlib.Path(args.mr134).read_text(encoding="utf8"))
    doc=json.loads(pathlib.Path(args.mr137).read_text(encoding="utf8"))
    raw_archive=pathlib.Path(args.archive).read_bytes()
    assert hashlib.sha256(raw_archive).hexdigest()==doc["source_verification"]["archive_sha256"]
    with zipfile.ZipFile(args.archive) as z:
        assert z.testzip() is None and len(z.namelist())==454
        raw=z.read("G04_research.sqlite")
    assert hashlib.sha256(raw).hexdigest()==doc["source_verification"]["sqlite_sha256"]
    ledger={r["row"]:r for r in contract["egp_admission_ledger"]}
    old={p["id"]:p for p in contract["packet_ledger"]}
    ids=[]; sc=0
    with tempfile.TemporaryDirectory() as td:
        f=pathlib.Path(td)/"input.sqlite"; f.write_bytes(raw)
        with sqlite3.connect(f.as_uri()+"?mode=ro",uri=True) as conn:
            assert conn.execute("pragma integrity_check").fetchone()==("ok",)
            assert not conn.execute("pragma foreign_key_check").fetchall()
            payloads={i:json.loads(x) for i,x in conn.execute("select id,payload from source")}
            source_egp={int(i.split(":")[1]):p for i,p in payloads.items() if i.startswith("EGP:") and p.get("effective_descriptor",{}).get("level") in ("A1","A2")}
            assert len(source_egp)==374
            assert set(source_egp)=={r for r,x in ledger.items() if x["disposition"]!="QUARANTINE"}
            for pack in doc["packets"]:
                key=pack["packet"]; expected=old[key]["row_ids"]
                sub=[r for scope in pack["scopes"] for r in scope["rows"]]
                assert sorted(sub)==sorted(expected)==sorted(pack["original_row_ids"])
                assert len({s["scope_id"] for s in pack["scopes"]})==len(pack["scopes"])
                for scope in pack["scopes"]:
                    assert sorted(r["row"] for r in scope["dispositions"])==sorted(scope["rows"])
                    for r in scope["dispositions"]:
                        i=r["row"]; row=ledger[i]
                        assert row["packet"]==key and row["admission"]=="NOT_APPROVED"
                        assert r["source_disposition"]==row["disposition"]
                        assert r["source_route"]==row["source_node_route"]
                        assert row["disposition"] not in ("QUARANTINE","TEACHING_HOLD")
                        assert source_egp[i]["effective_descriptor"]["level"]==pack["level"]
                ids+=sub;sc+=len(pack["scopes"])
            for row in doc["pilot"]["row_details"]:
                assert set(row["giu_refs"])==set(source_egp[row["row"]]["giu_ids"])
                assert all("GIU:"+g in payloads for g in row["giu_refs"])
            for rel in doc["pilot"]["relations"]:
                assert not rel["hard_dependency"] and rel["type"]!="REQUIRED"
                for ep in (rel["from"],rel["to"]):
                    i,*facet=ep.split(":")
                    assert int(i) in ids
                    if facet: assert facet[0] in doc["pilot"]["facet_keys"][i]
    assert len(ledger)==400 and len(doc["packets"])==64 and set(p["packet"] for p in doc["packets"])==set(old)
    assert len(ids)==len(set(ids))==371
    assert sc==doc["checks"]["scope_candidates"]
    assert set(ids)=={i for i,r in ledger.items() if r["packet"] is not None}
    assert len(doc["pilot"]["row_details"])==19
    assert doc["formal_curriculum"] is False and doc["canonical_admission"] is False and doc["execution_allowed"] is False and doc["g05_handoff"]=="LOCKED"
    print(json.dumps({"status":"PASS_SCOPED_STRUCTURE","packets":64,"source_rows":371,"scope_candidates":sc,"pilot_rows":19,"relations":len(doc["pilot"]["relations"]),"duplicate_rows":0,"hard_dependencies":0,"admission":0},sort_keys=True))
if __name__=="__main__": main()
