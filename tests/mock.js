window.__calls=[];window.__vtype='conceptmap';window.__saved=[];window.__spoken=[];
(function(){
 const sents=p=>[...p.matchAll(/^\[(S\d+)\] (.*)$/gm)].map(m=>({id:m[1],t:m[2]}));
 async function json(prompt){window.__calls.push(prompt.slice(0,60));await new Promise(r=>setTimeout(r,60));
  if(prompt.includes('instructional designer')){const S=sents(prompt);const n=S.slice(0,6);const ty=window.__vtype;
   const nodes=n.map((s,i)=>({id:'n'+(i+1),label:s.t.split(' ').slice(0,2).join(' '),year:ty==='timeline'?1850+i*5:0,date:ty==='timeline'?String(1850+i*5):'',value:ty==='chart'?(i+1)*10:0,unit:ty==='chart'?'km':'',symbol:ty==='formula'?['v','d','t','a','b','c'][i]:'',claim:{text:s.t,src:[s.id]}}));
   const frames=S.slice(0,5).map((s,i)=>({title:'Scena '+(i+1),focus:'n'+(i+1),claims:[{text:s.t,src:[s.id]}]}));
   frames[1].claims.push({text:'Aceasta este o afirmație inventată de model.',src:['S999']});
   return{subject:'Test',chapter:'Capitol test',title:'Lecție test '+ty,visual:{type:ty,title:'Vizual',formula:ty==='formula'?'v = d / t':'',nodes},frames,keyPoints:[{text:S[0].t,src:[S[0].id]}],
    questions:[{q:'Î1?',options:['a','b','c','d'],answer:0,explain:'e1',src:[S[0].id],frame:0,node:'n1'},{q:'Î2?',options:['Adevărat','Fals'],answer:0,explain:'e2',src:[S[1].id],frame:1,node:''},{q:'Î3?',options:['x','y','z','w'],answer:2,explain:'e3',src:[S[2].id],frame:9,node:'zz'}]}}
  if(prompt.includes('strict fact-checker')){const ids=[...prompt.matchAll(/^((?:C|g|u)[\w]+)\nCLAIM: (.*)$/gm)];return ids.map(m=>({id:m[1],verdict:/ADN|Alpi|Iași|azot|animală|rapidă|cauza/.test(m[2])?'none':'full',reason:'mock'}))}
  if(prompt.includes('Translate this school lesson')){const j=JSON.parse(prompt.slice(prompt.indexOf('{')));const tr=o=>typeof o==='string'?'EN '+o:Array.isArray(o)?o.map(tr):Object.fromEntries(Object.entries(o).map(([k,v])=>[k,tr(v)]));return tr(j)}
  if(prompt.includes('generally true but is NOT stated'))return{text:'Fotosinteza a fost descoperită în secolul XVIII.',cite:'S1'};
  throw{code:'unknown',message:'no mock'}}
 const sample=async(input,opts)=>{window.__calls.push('sample:'+String(input).slice(0,30));if(opts&&opts.images)return{text:'Text transcris din imagine. Frunza are stomate prin care intră dioxidul de carbon.'};return{text:'ok'}};
 sample.json=json;sample.limits=async()=>({images:true});
 const tts={speak:(x)=>{window.__spoken.push(x);return new Promise(r=>setTimeout(r,80))},stop(){},onState(){},pause(){},resume(){}};
 const dl={save:async o=>{window.__saved.push(o.filename)}};
 window.claude={use:async n=>n==='sample'?sample:n==='tts'?tts:n==='downloads'?dl:null};
})();
