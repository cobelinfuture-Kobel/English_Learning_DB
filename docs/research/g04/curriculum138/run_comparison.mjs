import {readFileSync,writeFileSync} from 'node:fs';
import {compare} from './compare_sequences.mjs';
const root=new URL('../',import.meta.url),load=p=>JSON.parse(readFileSync(new URL(p,root),'utf8'));
const d=load('curriculum137/MR137_scope_refinement.json'),m=load('curriculum133/A1_A2_integrated_spiral_candidate.json'),c=load('curriculum134/MR134_acceptance_contract.json'),a=load('curriculum135/MR135_global_audit_decision.json'),r=load('curriculum138/MR138_sequence_comparison.json');
const out=compare(d,m,c,a,r.config);if(JSON.stringify(out)!==JSON.stringify(r.comparison))throw Error('comparison mismatch');
if(process.argv[2])writeFileSync(process.argv[2],JSON.stringify(out,null,2)+'\n');console.log(JSON.stringify({status:'PASS_SCOPED_COMPARISON',metrics:out.outputs.map(x=>({id:x.id,...x.metrics})),counts:out.counts},null,2));
