// HIS director v0.2 review scoring; no writes or media inspection.
import {readFileSync} from "node:fs";
function scoreReview(r){
 const req={narrative:[20,"motion","audio","viewer_check","script_sources"],composition:[15,"frames"],motion:[15,"motion"],continuity:[15,"motion"],history:[15,"motion","script_sources","rights_verified"],pacing:[10,"motion","audio","script_sources"],sound:[10,"motion","audio"]};
 const errors=[],missing=[];let total=0;
 for(const [k,[w,...modes]] of Object.entries(req)){const d=r?.dimensions?.[k];if(!d){errors.push("missing dimension "+k);continue;}if(d.score===null){missing.push(k);continue;}if(!Number.isInteger(d.score)||d.score<0||d.score>5){errors.push("invalid score "+k);continue;}if(!Array.isArray(d.evidence)||!d.evidence.some(e=>typeof e==="string"&&e.trim()))errors.push("missing evidence "+k);for(const mode of modes)if(r?.inspection?.[mode]!==true)errors.push(k+" requires "+mode);total+=w*d.score/5;}
 const requiredGates=["historical","rights","holds","spend","composition","review","provenance"];const open=requiredGates.filter(k=>r?.gates?.[k]!=="clear");const complete=errors.length===0&&missing.length===0;const low=complete&&Object.keys(req).some(k=>r.dimensions[k].score<3);
 const eligible=complete&&!open.length&&!low&&r.dimensions.history.score>=4&&total>=80;
 return {errors,unmeasured:missing,open_gates:open,weighted_score:complete?Math.round(total*100)/100:null,decision:eligible?"GO_CANDIDATE_ONLY":"ADJUST_OR_BLOCKED",note:"Structural check only; human/source evidence still must be verified."};
}
if(process.argv.length!==3){console.error("Usage: node production/scripts/director/score_review.mjs <review.json>");process.exitCode=2;}else{try{const result=scoreReview(JSON.parse(readFileSync(process.argv[2],"utf8")));console.log(JSON.stringify(result,null,2));process.exitCode=result.errors.length?1:0;}catch(e){console.error(e.message);process.exitCode=2;}}
