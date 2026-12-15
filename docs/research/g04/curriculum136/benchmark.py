"""MR136 component-level reproduction, not original project end-to-end.
Input frozen App02 archive; no training, no network, no curriculum mutation.
"""
import json, sqlite3, zipfile, hashlib, itertools, tempfile, pathlib, sys
from collections import Counter
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import KFold
import sklearn
GROUPS={'N':[777,778,781,752,311],'B':[1030,1186,1216,804,798,179],'D':[329,346,751,327],'Q':[787,357,318,749]}
SOFT=[('N','D'),('N','Q')]
BASE=('N','B','D','Q')
def run(archive):
    z=zipfile.ZipFile(archive)
    raw=z.read('G04_research.sqlite'); sha=hashlib.sha256(raw).hexdigest()
    assert sha=='c5e98d49928768d8b5c009428147f0bceaa92f142e22e570e350a8728b236817'
    with tempfile.TemporaryDirectory() as td:
        p=pathlib.Path(td)/'input.sqlite'; p.write_bytes(raw)
        with sqlite3.connect(p.as_uri()+'?mode=ro',uri=True) as c:
            assert c.execute('pragma integrity_check').fetchone()==('ok',)
            src={r[0]:json.loads(r[1]) for r in c.execute('select id,payload from source')}
    ids=sum(GROUPS.values(),[])
    owner={i:k for k,v in GROUPS.items() for i in v}
    links={i:set(src[f'EGP:{i}']['giu_ids']) for i in ids}
    assert all(src[f'EGP:{i}']['effective_descriptor']['level']=='A1' for i in ids)
    assert all('GIU:'+x in src for v in links.values() for x in v)
    # LCPRE-inspired C-R-C only: co-resource links are bidirectional by construction.
    shared=[(i,j,sorted(links[i]&links[j])) for i,j in itertools.combinations(ids,2) if links[i]&links[j]]
    cross=[(i,j,r) for i,j,r in shared if owner[i]!=owner[j]]
    group_links=Counter(tuple(sorted((owner[i],owner[j]))) for i,j,_ in cross)
    # Every permutation checked against the same two inherited soft preferences.
    perms=[list(p) for p in itertools.permutations(BASE) if all(p.index(a)<p.index(b) for a,b in SOFT)]
    # Literal word matching baseline: token cosine similarity of actual EGP descriptions, symmetric.
    docs=[src[f'EGP:{i}']['effective_descriptor']['can_do'] for i in ids]
    x=TfidfVectorizer(ngram_range=(1,2)).fit_transform(docs); sim=(x@x.T).toarray()
    threshold=[]
    for t in [0.05,0.10,0.20,0.30]:
        pairs=[(ids[i],ids[j]) for i,j in itertools.combinations(range(len(ids)),2) if sim[i,j]>t]
        threshold.append({'threshold':t,'unordered_pairs':len(pairs),'cross_group_pairs':sum(owner[i]!=owner[j] for i,j in pairs),'directed_candidates_if_both':len(pairs)*2})
    # Reproduce control-flow defect train.py: next(kfold.split(...)) on each iteration,
    # compared to one complete seeded KFold iterator. Synthetic 100 indices, 5 folds.
    n=100;k=5
    np.random.seed(136); cv=KFold(n_splits=k,shuffle=True)
    bad=[next(cv.split(np.arange(n)))[1] for _ in range(k)]
    good=[te for tr,te in KFold(n_splits=k,shuffle=True,random_state=136).split(np.arange(n))]
    def stats(s):
        counts=Counter(int(i) for a in s for i in a)
        return {'test_assignments':sum(counts.values()),'unique_test_indices':len(counts),'never_tested':n-len(counts),'tested_more_than_once':sum(v>1 for v in counts.values()),'max_test_count':max(counts.values())}
    # Reproduce tfidf.py 12/29 index drift when dropping duplicate descriptions.
    resource=[('R1','apple book'),('R2','apple book'),('R3','chair')]
    corpus=list(dict.fromkeys(d for _,d in resource))
    scores=TfidfVectorizer(vocabulary=['chair','apple','book']).fit_transform(corpus).toarray()
    wrong=[resource[i][0] for i,v in enumerate(scores[:,0]) if v>.05]
    right=[rid for rid,d in resource if 'chair' in d.split()]
    # DeepTutor mastery.py: weighted last five scores with 1/2 attempt caps.
    def mastery(history):
        if not history:return 0.0
        recent=history[-5:]; weights=[.5,.7,.85,.95,1.][-len(recent):]
        return min(sum(w*max(0,min(1,float(c))) for w,c in zip(weights,recent))/sum(weights),{1:.5,2:.8}.get(len(recent),1.))
    mastery_cases=[{'history':h,'score':round(mastery(h),6)} for h in [[1],[1,1],[1,1,1],[1,1,1,0],[0,0,1,1,1]]]
    # DeepTutor cycle heuristic: rationale length, not evidence quality. Constructed counterexample.
    edges=[('N','D','source row 311','SUPPORTED_CANDIDATE'),('D','N','a long plausible but unverified rationale for the opposite ordering','UNSUPPORTED')]
    dropped=min(edges,key=lambda e:len(e[2])); assert dropped[3]=='SUPPORTED_CANDIDATE'
    # DeepSearch fallback behavior is static source inspection, not LLM execution.
    return {'scope':'MR136 source-linked component benchmark, not pedagogical efficacy or neural model reproduction','sqlite_sha256':sha,'sklearn':sklearn.__version__,'source_rows':len(ids),'group_ids':GROUPS,'GIU_refs':sum(len(v) for v in links.values()),'distinct_GIU_refs':len(set().union(*links.values())),'CRC_shared_pairs':len(shared),'CRC_cross_group_pairs':len(cross),'CRC_pairs':shared,'group_link_counts':{'-'.join(k):v for k,v in sorted(group_links.items())},'all_possible_directed_pairs':len(ids)*(len(ids)-1),'CRC_bidirectional_candidate_arcs':2*len(shared),'CRC_direction_inference':'NOT_IDENTIFIABLE_FROM_SHARED_RESOURCE_ALONE','threshold_sensitivity':threshold,'permutations_total':24,'permutations_satisfying_inherited_soft_edges':perms,'baseline_satisfies':list(BASE) in perms,'prerequisite_precision_recall':'NOT_MEASURABLE_NO_INDEPENDENT_LABELS','KFold_synthetic_original_control_flow':stats(bad),'KFold_synthetic_single_iterator':stats(good),'TFIDF_duplicate_counterexample':{'source_expected':right,'original_position_mapping':wrong,'mismatch':wrong!=right},'DeepTutor_mastery_component_cases':mastery_cases,'DeepTutor_cycle_counterexample':{'dropped_edge':list(dropped),'validity':'constructed test; not an actual educational edge proof'},'learner_tests':0,'formal_admission':0}
if __name__=='__main__':
    result=run(sys.argv[1]); text=json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)+'\n'; pathlib.Path(sys.argv[2]).write_text(text,encoding='utf8'); print(text)
