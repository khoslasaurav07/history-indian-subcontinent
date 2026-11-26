// HIS Director plan structural validator. Read-only; no generation or writes.
import {readFileSync} from "node:fs";
function validatePlan(p){
 const errors=[];const req=["version","episode","source_commit","scope","stage","duration_s","budget","approvals","held_assets","continuity","shots","metrics","next_action"];
 for(const k of req)if(p?.[k]===undefined||p[k]===null)errors.push("missing "+k);
 if(errors.length)return errors;
 if(!["planning","review","production","rough_cut","locked"].includes(p.stage))errors.push("invalid stage");
 if(!Number.isFinite(p.duration_s)||p.duration_s<=0)errors.push("invalid duration");
 if(!Array.isArray(p.held_assets)||!Array.isArray(p.shots)||!p.shots.length||!Array.isArray(p.approvals)){errors.push("invalid arrays");return errors;}
 const b=p.budget; if(!Number.isFinite(b?.authorized_new_spend_usd)||!Number.isFinite(b?.proposed_new_spend_usd)||b.authorized_new_spend_usd<0||b.proposed_new_spend_usd<0||b.proposed_new_spend_usd>b.authorized_new_spend_usd)errors.push("spend outside authorization");
 let end=0;const ids=new Set();
 for(const s of p.shots){const label=s?.id??"(missing ID)";for(const k of ["id","start_s","end_s","beat","claims","assets","evidence_class","visual_target","camera","transition","alternatives","method","status","blockers","qa","attempt_count"])if(s?.[k]===undefined)errors.push(label+": missing "+k);
 if(typeof s.id!=="string"||!s.id.trim()||ids.has(s.id))errors.push(label+": invalid/duplicate ID");ids.add(s.id);
 if(!Number.isFinite(s.start_s)||!Number.isFinite(s.end_s)||Math.abs(s.start_s-end)>0.011||s.end_s<=s.start_s)errors.push(label+": gap, overlap or nonpositive duration");end=s.end_s;
 if(!Array.isArray(s.claims)||!s.claims.length||!Array.isArray(s.assets)||!Array.isArray(s.blockers)||!Array.isArray(s.alternatives)){errors.push(label+": invalid arrays");continue;}
 if(s.assets.some(a=>p.held_assets.includes(a)))errors.push(label+": held asset used");
 if(!["planning","review_candidate","blocked","accepted"].includes(s.status))errors.push(label+": invalid shot status");
 if(s.status==="accepted"&&(s.blockers.length||!s.qa||!s.approval_evidence))errors.push(label+": acceptance lacks scoped approval/QA or has blockers");
 if(s.attempt_count!==null&&(!Number.isInteger(s.attempt_count)||s.attempt_count<0||s.attempt_count>3))errors.push(label+": retry cap exceeded or invalid");
 if(p.stage==="locked"&&s.status!=="accepted")errors.push(label+": cannot lock unaccepted shot");
 }
 if(Math.abs(end-p.duration_s)>0.011)errors.push("timeline duration mismatch");
 if(p.stage==="locked"&&(!p.approvals.length||p.approvals.some(a=>a.status!=="approved")))errors.push("lock requires reconciled approvals");
 return errors;
}
if(process.argv.length!==3){console.error("Usage: node production/scripts/director/validate_plan.mjs <plan.json>");process.exitCode=2;}else{try{const p=JSON.parse(readFileSync(process.argv[2],"utf8"));const errors=validatePlan(p);console.log(errors.length?errors.join("\n"):"PASS: structural checks only; not historical or editorial approval.");process.exitCode=errors.length?1:0;}catch(e){console.error(e.message);process.exitCode=2;}}
