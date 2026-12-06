(function(){const mk=(n,l)=>({name:n,lang:l,voiceURI:n,localService:false});
const VS=[mk('Microsoft Alina Online (Natural) - Romanian (Romania)','ro-RO'),mk('Microsoft Emil Online (Natural) - Romanian (Romania)','ro-RO'),mk('Microsoft Aria Online (Natural) - English (United States)','en-US'),mk('Microsoft Guy Online (Natural) - English (United States)','en-US'),mk('Microsoft Sonia Online (Natural) - English (United Kingdom)','en-GB'),mk('Microsoft Ryan Online (Natural) - English (United Kingdom)','en-GB')];
window.__utt=[];window.SpeechSynthesisUtterance=function(t){this.text=t};
const ss={getVoices:()=>VS,speak:u=>{window.__utt.push({v:u.voice&&u.voice.name,p:u.pitch,r:u.rate,t:u.text});setTimeout(()=>u.onend&&u.onend(),30)},cancel(){},onvoiceschanged:null};
Object.defineProperty(window,'speechSynthesis',{value:ss,configurable:true});})();
