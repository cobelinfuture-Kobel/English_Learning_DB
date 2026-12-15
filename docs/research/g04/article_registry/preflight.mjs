import {canonical} from './registry.mjs';
function preflight(state,catalog,candidate){
 const source=catalog.sources.find(s=>s.id===candidate.source_id);
 if(!source)return{decision:"HOLD_UNKNOWN_SOURCE"};
 if(source.automated_collection_allowed===false)return{decision:"HOLD_SOURCE_POLICY"};
 const url=canonical(candidate.url);
 const matches=state.articles.filter(x=>(candidate.work_key&&candidate.work_key===x.work_key)||x.versions.some(v=>v.canonical_url===url||(candidate.native_id&&v.source_id===candidate.source_id&&v.native_id===candidate.native_id)));
 if(matches.length>1||candidate.identity_status==="UNCERTAIN")return{decision:"HOLD_IDENTITY"};
 if(matches.length)return{decision:"SKIP_NO_ARTICLE_OPEN",article_id:matches[0].article_id};
 if(state.articles.some(x=>x.title.toLowerCase()===candidate.title.toLowerCase())&&!candidate.distinct_work_evidence)return{decision:"HOLD_TITLE_COLLISION"};
 return{decision:"ALLOW_MANUAL_REVIEW_NOT_RIGHTS_CLEARANCE"};
}
export {preflight};
