import {DEFAULT,LAYERS,normalize,edit,offsets} from './model.mjs';
import {objects,layers} from './data.mjs';
const $=s=>document.querySelector(s);
const menu=$('[data-menu]'),nav=$('[data-nav]');menu.hidden=false;menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.dataset.open=String(open)});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.dataset.open==='true'){menu.setAttribute('aria-expanded','false');nav.dataset.open='false';menu.focus()}});
const viewer=$('[data-viewer]');
if(viewer){
 const params=new URLSearchParams(location.search);let state=normalize({...DEFAULT,object:params.get('object')});
 const object=$('#object'),separation=$('#separation'),selected=$('#selected'),status=$('[data-status]'),groups=[...document.querySelectorAll('[data-object-group]')],checks=[...document.querySelectorAll('input[data-layer-toggle]')];
 function render(){
  object.value=state.object;separation.value=String(state.separation);selected.value=state.selected;
  const transforms=offsets(state);
  groups.forEach(g=>{g.dataset.active=String(g.dataset.objectGroup===state.object);g.querySelectorAll('[data-layer]').forEach(layer=>{const id=layer.dataset.layer;layer.dataset.visible=String(state.visible.includes(id));layer.dataset.selected=String(state.selected===id);layer.setAttribute('transform','translate(0 '+transforms[id]+')')})});
  checks.forEach(c=>c.checked=state.visible.includes(c.dataset.layerToggle));
  const detail=layers.find(l=>l.id===state.selected),entry=objects.find(o=>o.id===state.object);
  $('[data-detail-title]').textContent=detail.name;$('[data-detail-note]').textContent=detail.note;
  $('[data-detail-state]').textContent=state.visible.includes(state.selected)?'Selected layer is visible.':'Selected layer is hidden.';
  $('[data-summary]').textContent=entry.title+' / '+state.visible.length+' of '+LAYERS.length+' layers visible / '+state.separation+' separation';
  $('[data-separation-value]').textContent=state.separation+'%';
 }
 function apply(action,value,message){state=edit(state,action,value);render();status.textContent=message}
 object.addEventListener('input',()=>apply('object',object.value,'Artwork changed.'));
 separation.addEventListener('input',()=>apply('separation',Number(separation.value),'Layer separation changed.'));
 selected.addEventListener('input',()=>apply('select',selected.value,'Layer reading selected.'));
 checks.forEach(c=>c.addEventListener('input',()=>apply('toggle',c.dataset.layerToggle,'Layer visibility changed.')));
 $('[data-isolate]').addEventListener('click',()=>apply('isolate',null,'Selected visual layer isolated.'));
 $('[data-show]').addEventListener('click',()=>apply('show',null,'All visual layers restored.'));
 $('[data-reset]').addEventListener('click',()=>apply('reset',null,'Original object reading restored.'));
 render();viewer.hidden=false;
}
