const assert=require("node:assert/strict");const fs=require("node:fs");const vm=require("node:vm");
const elements={};const standard={goal:"sponsor",category:"all",scope:"all",relFilter:"all",sort:"score"};
function get(id){return elements[id]??=( {value:standard[id]??"",innerHTML:"",textContent:"",add(){},addEventListener(){},setAttribute(){},classList:{toggle(){}}});}
const context=vm.createContext({console,Option:function(text,value){this.text=text;this.value=value},document:{getElementById:get,querySelectorAll:()=>[]},assert,Blob,URL,setTimeout});
const body=fs.readFileSync("index.html","utf8");
const js=[...body.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]).join("\n");
vm.runInContext(js,context);assert.equal(get("count").textContent,"140 organisations");assert.match(get("detail").innerHTML,/Chiesi Nordic/);
get("goal").value="speaker";vm.runInContext("selected=null;render()",context);
assert.match(get("count").textContent,/140/);
get("scope").value="Greater Stockholm";vm.runInContext("render()",context);assert.equal(get("count").textContent,"78 organisations");
get("category").value="Pharma";vm.runInContext("render()",context);assert.equal(get("count").textContent,"38 organisations");
get("search").value="qwerty-no-match";vm.runInContext("render()",context);assert.equal(get("count").textContent,"0 organisations");
get("search").value="";get("relFilter").value="public";vm.runInContext("render()",context);assert.equal(get("count").textContent,"2 organisations");
assert.match(get("detail").innerHTML,/Chiesi Nordic/);
console.log("JS render/filter/relationship checks passed (mock DOM; no visual browser test).");
