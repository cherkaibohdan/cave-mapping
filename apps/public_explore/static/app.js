'use strict';
const $=id=>document.getElementById(id), {places,filterPlaces,cleanState}=Terra;
const key='terra-public-v1';
let state={saved:[],logs:[]},map,markers,selected=null;
const accessLabels={Tour:'Ticketed / guided',Trail:'Public trail',Viewpoint:'Viewpoint only'};
function notice(message){$('storage-notice').textContent=message;$('storage-notice').hidden=!message;}
try{state=cleanState(JSON.parse(localStorage.getItem(key)||'{}'));}catch{notice('Browser storage is unavailable or unreadable. Your changes will stay in this session; export a backup.');}
function persist(){try{localStorage.setItem(key,JSON.stringify(state));}catch{notice('Could not save to this device. Changes are available only in this session; export a backup.');}}
function node(tag,text,className){const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(className)e.className=className;return e;}
function button(text,action,className){const b=node('button',text,className);b.type='button';b.addEventListener('click',action);return b;}
function saveButton(p){const saved=state.saved.includes(p.id);const b=button(saved?'✓ Saved':'+ Save',()=>{state.saved=state.saved.includes(p.id)?state.saved.filter(id=>id!==p.id):[...state.saved,p.id];persist();render();const active=state.saved.includes(p.id);b.textContent=active?'✓ Saved':'+ Save';b.setAttribute('aria-pressed',String(active));b.setAttribute('aria-label',`${active?'Unsave':'Save'} ${p.name}`);});b.setAttribute('aria-label',`${saved?'Unsave':'Save'} ${p.name}`);b.setAttribute('aria-pressed',String(saved));return b;}
function currentView(){return location.hash.split('/')[1]||'';}
function render(){
 const view=currentView(),journal=view==='journal';
 document.querySelector('.workspace').hidden=journal;$('journal').hidden=!journal;
 ['discover','saved','journal'].forEach(n=>$(n+'-nav').classList.toggle('active',n===(journal?'journal':view==='saved'?'saved':'discover')));
 $('saved-count').textContent=state.saved.length;$('view-title').textContent=view==='saved'?'Saved places':'Discover places';
 const results=filterPlaces(places,{query:$('search').value,type:$('type').value,access:$('access').value,savedOnly:view==='saved',saved:state.saved});
 $('result-count').textContent=`${results.length} ${results.length===1?'place':'places'}`;$('results').replaceChildren();
 for(const p of results){const card=node('article',undefined,'card'),body=node('div'),link=node('a');link.href=`#/place/${p.id}`;link.append(node('span',`${p.type.toUpperCase()} / ${p.region.toUpperCase()}`,'category'),node('h3',p.name));body.append(link,node('p',p.tag),node('span',accessLabels[p.access],'badge'));card.append(body,saveButton(p));$('results').append(card);}
 if(!results.length)$('results').append(node('p',view==='saved'?'No saved places match. Save a place from Discover or reset your filters.':'No places match these filters. Try another state or reset your filters.'));
 if(map){markers.clearLayers();for(const p of results){const marker=L.marker([p.lat,p.lng],{icon:L.divIcon({className:'',html:`<div class="marker ${p.type.toLowerCase().replaceAll(' ','-')}"></div>`,iconSize:[25,25],iconAnchor:[12,25]}),title:p.name,alt:p.name});const label=node('a',p.name);label.href=`#/place/${p.id}`;marker.bindPopup(label).addTo(markers);marker.on('click',()=>{location.hash=`/place/${p.id}`;});}if(!journal)requestAnimationFrame(()=>map.invalidateSize());}
 renderJournal();return results;
}
function deleteButton(log){let pending=false;const b=button('Delete entry',()=>{if(!pending){pending=true;b.textContent='Confirm delete';return;}state.logs=state.logs.filter(l=>l.id!==log.id);persist();renderJournal();});return b;}
function renderJournal(){const target=$('entries');target.replaceChildren();const logs=[...state.logs].sort((a,b)=>b.date.localeCompare(a.date));if(!logs.length)target.append(node('p','Your journal starts with a visit. Open a place and add a field note.'));for(const log of logs){const p=places.find(p=>p.id===log.placeId),entry=node('article',undefined,'entry'),link=node('a',p.name);link.href=`#/place/${p.id}`;const title=node('h3');title.append(link);entry.append(title,node('small',log.date),node('p',log.note),deleteButton(log));target.append(entry);}}
function showDetail(p,open=true){
 selected=p.id;document.title=`${p.name} — Terra`;const target=$('detail-content');target.replaceChildren();
 const title=node('h2',p.name);title.id='detail-title';target.append(node('p',`${p.type.toUpperCase()} / ${p.region.toUpperCase()}`,'eyebrow'),title,node('div','EXPLORE BELOW ↘','detail-art'),node('p',p.description),saveButton(p));
 for(const [heading,text] of [['Access & permission',p.rules],['Before you go',p.hazards],['Location confidence',p.precision]])target.append(node('h3',heading),node('p',text));
 const source=node('a','Check official access & visitor information ↗','source-link');source.href=p.source;source.target='_blank';source.rel='noopener noreferrer';target.append(source,node('p',`${p.manager} · Source reviewed ${p.reviewed}. This is not a live closure check.`,'metadata'));
 const form=node('form'),dateLabel=node('label','Visit date'),date=node('input');date.type='date';date.required=true;date.id='visit-date';dateLabel.htmlFor=date.id;const today=new Date(),dateString=`${today.getFullYear()}-${String(today.getMonth()+1).padStart(2,'0')}-${String(today.getDate()).padStart(2,'0')}`;date.value=dateString;date.max=dateString;
 const noteLabel=node('label','Field note'),note=node('textarea');note.id='visit-note';noteLabel.htmlFor=note.id;note.required=true;note.maxLength=2000;note.rows=3;note.placeholder='What stood out? Keep sensitive location information out of your notes.';const submit=node('button','Add to my journal','primary');submit.type='submit';const status=node('p');status.setAttribute('role','status');
 form.append(node('h3','Remember the experience'),node('p','Stored only in this browser. Export to keep a backup.'),dateLabel,date,noteLabel,note,submit,status);form.addEventListener('submit',e=>{e.preventDefault();if(!form.reportValidity()||!note.value.trim())return;if(state.logs.length>=1000){status.textContent='Journal full. Export a backup and remove older entries first.';return;}state.logs.push({id:crypto.randomUUID?crypto.randomUUID():`${Date.now()}-${Math.random()}`,placeId:p.id,date:date.value,note:note.value.trim()});persist();note.value='';status.textContent='Added to your journal.';renderJournal();});target.append(form);
 if(open&&!$('detail').open)$('detail').showModal();
}
function route(){
 const view=currentView();if(view!=='place'&&$('detail').open)$('detail').close();if(view!=='about'&&$('about').open)$('about').close();
 render();if(view==='place'){const p=places.find(p=>p.id===location.hash.split('/')[2]);if(p)showDetail(p);else{notice('That place is not in the public catalogue.');location.hash='/';}}else if(view==='about'){if(!$('about').open)$('about').showModal();}else{selected=null;document.title='Terra — Explore below';}
}
function fit(){const results=render();if(map&&results.length)map.fitBounds(results.map(p=>[p.lat,p.lng]),{padding:[55,65],maxZoom:8});}
try{if(typeof L==='undefined')throw Error('Map library unavailable');map=L.map('map',{scrollWheelZoom:false}).setView([38.7,-96],4);markers=L.layerGroup().addTo(map);let failures=0;L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:18,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'}).on('tileerror',()=>{if(++failures>=3)$('map-status').hidden=false;}).addTo(map);}catch{$('map-status').hidden=false;}
['search','type','access'].forEach(id=>$(id).addEventListener(id==='search'?'input':'change',render));$('clear').onclick=()=>{['search','type','access'].forEach(id=>$(id).value='');fit();};$('fit').onclick=fit;
$('close-detail').onclick=()=>location.hash='/';$('detail').addEventListener('cancel',e=>{e.preventDefault();location.hash='/';});$('close-about').onclick=()=>location.hash='/';$('about').addEventListener('cancel',e=>{e.preventDefault();location.hash='/';});
$('export').onclick=()=>{const blob=new Blob([JSON.stringify({version:1,exportedAt:new Date().toISOString(),...state},null,2)],{type:'application/json'}),url=URL.createObjectURL(blob),a=node('a');a.href=url;a.download='terra-journal.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);};
window.addEventListener('hashchange',route);route();
