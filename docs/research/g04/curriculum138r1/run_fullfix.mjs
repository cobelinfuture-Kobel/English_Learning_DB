import {readFileSync,writeFileSync} from 'node:fs';
import {compare} from '../curriculum138/compare_sequences.mjs';
import {fullfix} from './fullfix.mjs';
import {mutationCases,facetMutations} from './mutations.mjs';
const load=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8')),clone=x=>JSON.parse(JSON.stringify(x));
const d=load('../curriculum137/MR137_scope_refinement.json'),m=load('../curriculum133/A1_A2_integrated_spiral_candidate.json'),c=load('../curriculum134/MR134_acceptance_contract.json'),a=load('../curriculum135/MR135_global_audit_decision.json'),j=load('../curriculum138/MR138_sequence_comparison.json'),r=load('./MR138R1_fullfix.json');
const authority={d,m,c,a,config:j.config},input={d,m,c,a,config:r.config},f=r.facet_spec,b=r.boundaries,moves=r.allowed_moves;
const run=(i=input,v=f)=>fullfix(compare,i,authority,v,b,moves);
const out=run();if(JSON.stringify(out)!==JSON.stringify(r.results)||JSON.stringify(run())!==JSON.stringify(out))throw Error('output mismatch');
const tests=[];for(const [id,mut] of mutationCases){const x=clone(input);mut(x);try{run(x);tests.push({id,rejected:false})}catch(e){tests.push({id,rejected:true,reason:String(e)})}}
for(const [id,mut] of facetMutations){const v=clone(f);mut(v);try{run(input,v);tests.push({id,rejected:false})}catch(e){tests.push({id,rejected:true,reason:String(e)})}}
if(!tests.every(t=>t.rejected)||JSON.stringify(tests)!==JSON.stringify(r.tests.negative))throw Error('mutation result mismatch');
const summary={status:'PASS_SCOPED_FULLFIX',counts:out.counts,negative_rejected:tests.length,tests};if(process.argv[2])writeFileSync(process.argv[2],JSON.stringify(summary,null,2)+'\n');console.log(JSON.stringify(summary,null,2));
