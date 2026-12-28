export const OBJECTS=Object.freeze(['halo','vessel','fold']);
export const LAYERS=Object.freeze(['silhouette','field','mark','shadow']);
export const DEFAULT=Object.freeze({object:'halo',separation:0,selected:'silhouette',visible:Object.freeze([...LAYERS])});
export function normalize(raw={}){
 const r=raw&&typeof raw==='object'?raw:{};
 return {object:OBJECTS.includes(r.object)?r.object:DEFAULT.object,separation:typeof r.separation==='number'&&Number.isFinite(r.separation)?Math.min(100,Math.max(0,Math.round(r.separation))):0,selected:LAYERS.includes(r.selected)?r.selected:DEFAULT.selected,visible:Array.isArray(r.visible)?LAYERS.filter(x=>r.visible.includes(x)):[...LAYERS]}
}
export function edit(raw,action,value){
 const s=normalize(raw);
 if(action==='object')return normalize({...s,object:value});
 if(action==='separation')return normalize({...s,separation:value});
 if(action==='select')return normalize({...s,selected:value});
 if(action==='toggle'&&LAYERS.includes(value))return normalize({...s,visible:s.visible.includes(value)?s.visible.filter(x=>x!==value):[...s.visible,value]});
 if(action==='isolate')return normalize({...s,visible:[s.selected]});
 if(action==='show')return normalize({...s,visible:[...LAYERS]});
 if(action==='reset')return normalize(DEFAULT);
 return s
}
export function offsets(raw){const s=normalize(raw);return Object.fromEntries(LAYERS.map((id,i)=>[id,Math.round((i-1.5)*s.separation*.8*100)/100||0]))}
