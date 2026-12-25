// Validate aggregation, filter and export logic in Node with a minimal DOM stub.
// This does not verify browser layout or screenshots.
const fs=require('fs'), vm=require('vm'), path=require('path'), assert=require('assert');
for(const file of ['Task_05_Rating_Genre_Analysis/outputs/audience_dashboard.html','Task_06_Business_Insights/outputs/business_dashboard.html']){
 const html=fs.readFileSync(path.join(__dirname,file),'utf8'),script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
 const elements={}; let exported=null,clicked=false;
 const get=id=>elements[id]??=( {value:id==='limit'?'10':'All',innerHTML:'',textContent:'',listeners:{},addEventListener(type,cb){this.listeners[type]=cb;}});
 const document={getElementById:get,querySelectorAll:()=>[],createElement:()=>({click(){clicked=true;}})};
 const ctx=vm.createContext({document,console,Blob,URL:{createObjectURL(blob){exported=blob;return "blob:test";},revokeObjectURL(){}},setTimeout(fn){fn();}});
 vm.runInContext(script,ctx);
 assert(get('status').textContent.includes('8,807 / 8,807'));
 assert(get('kpis').innerHTML.includes('6,131'));assert(get('kpis').innerHTML.includes('2,676'));
 get('type').value='TV Show';get('type').listeners.change();
 assert(get('status').textContent.includes('2,676 / 8,807'));
 get('period').value='2020';get('period').listeners.change();
 assert(!get('status').textContent.includes('2,676 / 8,807'));
 get('reset').listeners.click();assert(get('status').textContent.includes('8,807 / 8,807'));
 get('export').listeners.click();assert(clicked&&exported instanceof Blob);
 console.log('PASS: all / TV show / period filters, reset, CSV export:',file);
}
