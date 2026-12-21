import { $ } from "../utils/dom.js";
import { toast } from "../utils/dom.js";
    /* Progress za duge zadatke (indeksiranje / kreiranje kartica) */
    export function showJob(label,cur,total){
      const bar=$("jobBar"); if(!bar){toast(label);return;}
      bar.hidden=false; $("jobLabel").textContent=label;
      const f=$("jobFill"), c=$("jobCount");
      if(typeof cur==="number"&&total){f.classList.remove("indet");f.style.width=Math.round(cur/total*100)+"%";c.textContent=cur+" / "+total;}
      else{f.classList.add("indet");f.style.width="";c.textContent="";}
      if(/gotovo|otpremljeno|greška/i.test(label)){c.textContent=total?cur+" / "+total:"";f.classList.remove("indet");f.style.width="100%";}
    }
    export function hideJob(){const b=$("jobBar"); if(b)b.hidden=true;}
    $("jobDismiss")?.addEventListener("click",hideJob);
