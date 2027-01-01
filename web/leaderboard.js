'use strict';
const $=id=>document.getElementById(id), all=(s,r=document)=>Array.from(r.querySelectorAll(s));
const esc=t=>String(t??'').replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
const icons={
 book:'<path d="M12 6C9 4 5 4 2 5v14c3-1 7-1 10 1 3-2 7-2 10-1V5c-3-1-7-1-10 1Zm0 0v14"/>',
 arrow:'<path d="M4 12h16m-6-6 6 6-6 6"/>',
 down:'<path d="m6 9 6 6 6-6"/>',right:'<path d="m9 6 6 6-6 6"/>',
 up:'<path d="m6 15 6-6 6 6"/>', back:'<path d="M20 12H4m6-6-6 6 6 6"/>',
 ext:'<path d="M5 19 18 6M8 6h10v10"/>',
 download:'<path d="M12 3v12m-5-5 5 5 5-5M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4"/>',
 search:'<circle cx="10.5" cy="10.5" r="6.8"/><path d="m16 16 5 5"/>',
 filter:'<path d="M3 6h3m4 0h11M3 12h11m4 0h3M3 18h5m4 0h9"/><circle cx="8" cy="6" r="2"/><circle cx="16" cy="12" r="2"/><circle cx="10" cy="18" r="2"/>',
 settings:'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16m6-16v16"/>',
 cal:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 3v4m10-4v4M3 10h18"/>',
 coverage:'<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><path d="m14 17 2.5 3 5-6"/>',
 scores:'<path d="M4 20h16M6 16v-5m6 5V4m6 12V8" stroke-width="2.3"/>',
 inputs:'<path d="m2 7 10-5 10 5-10 5L2 7Zm0 5 10 5 10-5M2 17l10 5 10-5"/>',
 raw:'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M3 14h18M10 9v11"/>',
 close:'<path d="M6 6l12 12M6 18 18 6"/>', check:'<path d="m5 12 4 4L19 6"/>',
 info:'<circle cx="12" cy="12" r="9"/><path d="M12 11v5m0-9v.2"/>',
 mark:'<path d="M2 10v4m4-9v14M10 2v20m4-16v12m4-11v10m4-7v4" stroke-width="2.7"/>',
 data:'<ellipse cx="12" cy="5" rx="8.5" ry="3"/><path d="M3.5 5v14c0 4 17 4 17 0V5m-17 7c0 4 17 4 17 0"/>',
 box:'<path d="m12 2 9 5v10l-9 5-9-5V7l9-5Zm-9 5 9 5 9-5m-9 5v10"/>',
 wave:'<path d="M2 12h4l3-9 5 18 3-9h5"/>',
 c0:'<path d="M9 17c0-4-4-3-4-9a7 7 0 1 1 14 0c0 5-4 5-4 9H9Zm0 4h6m-3-4V9m-2 0 2 2 2-2"/>',
 c1:'<rect x="5" y="4" width="14" height="17" rx="2"/><rect x="9" y="2" width="6" height="4" rx="1" fill="white"/><path d="m8 13 3 3 5-6"/>',
 c2:'<rect x="4" y="7" width="16" height="13" rx="3"/><path d="M12 7V3m-2 0h4M8.5 12v2m7-2v2M2 12v3m20-3v3M10 17h4"/>',
 c3:'<path d="M2 10v4m4-8v12m4-15v18m4-14v10m4-12v14m4-9v4" stroke-width="2"/>',
 c4:'<path d="M12 2c3 2 5 3 9 4 0 7-2 12-9 16C5 18 3 13 3 6c4-1 6-2 9-4Z"/><path d="m8 12 3 3 5-6"/>'
};
const ic=(k,d=18)=>'<svg width="'+d+'" height="'+d+'" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+icons[k]+'</svg>';
icons.transpose='<path d="M5 10V4h15m-4 4 4-4-4-3M19 14v6H4m4-4-4 4 4 3"/>';
icons.cup='<path d="M6 3h12v5a6 6 0 0 1-12 0V3ZM6 5H2q0 7 5 7m11-7h4q0 7-5 7m-5 2v5m-4 2h8"/>';
icons.list='<path d="M8 5h13M8 12h13M8 19h13M3 5h.5M3 12h.5M3 19h.5"/>';
function heroArt(){
 let a='<svg aria-hidden="true" viewBox="0 0 940 190" preserveAspectRatio="none"><defs><linearGradient id="sweep"><stop stop-color="#ffbf48" stop-opacity="0"/><stop offset=".25" stop-color="#ffa447"/><stop offset=".55" stop-color="#ff6100"/><stop offset=".84" stop-color="#ff8136"/><stop offset="1" stop-color="#ffce63"/></linearGradient><linearGradient id="inner"><stop stop-color="#ff7515" stop-opacity="0"/><stop offset=".4" stop-color="#ff772f"/><stop offset=".65" stop-color="#ffc04e"/><stop offset="1" stop-color="#ff8924"/></linearGradient></defs>';
 for(let j=0;j<=155;j++){
  let x=5+j*6.1,amp=4+Math.exp(-(((x-585)/210)**2))*(7+36*(1+Math.sin(x/26))*Math.abs(Math.sin(x/6.4)+.17*Math.cos(x/38)));
  a+='<path d="M'+x.toFixed(1)+' '+(95-amp).toFixed(1)+'v'+(amp*2).toFixed(1)+'" stroke="#ff8236" stroke-width="2.6" stroke-linecap="round" opacity="'+(.17*Math.exp(-(((x-590)/345)**2))).toFixed(2)+'"/>';
 }
 for(let u=0;u<2;u++)for(let j=0;j<43;j++){
  let d='',s=j/42;
  for(let x=0;x<=940;x+=4){
   let h=Math.exp(-(((x-570)/330)**2)),base=102-10*Math.sin(x/123+s*1.8);
   let y=base+h*(u?30*Math.cos(x/63+2*s-.6)+42*Math.sin(x/80+s*3.2)-13*s:51*Math.cos(x/54+s*2.3+1.3)+22*Math.sin(x/31+s*2.4)+26*(s-.5)*Math.cos(x/42));
   d+=(x?'L':'M')+x+' '+y.toFixed(1);
  }
  a+='<path fill="none" stroke="url(#'+(u?'inner':'sweep')+')" stroke-width="'+(u?.77:.97)+'" opacity="'+((u?.15:.3)+.2*s)+'" d="'+d+'"/>';
 }
 $('art').innerHTML=a+'</svg>';
}
const modelBadge=i=>{
 const name=profileIds[i];
 let p='';
 if(name.startsWith('qwen-'))p=Array.from({length:3},(_,n)=>'<path transform="rotate('+120*n+' 12 12)" d="M4.1 6.7L9 6.7 12 1.4l5 8.6h-3.4L12 7.2l-1.5 2.7H6l-1.8 3.2L2.5 10Z" fill="#7357ed" />').join('');
 if(name.startsWith('gpt-'))p=Array.from({length:6},(_,n)=>'<path d="M12 6.2V15l5.4 3.2A5.1 5.1 0 0 0 20 9.3l-5-2.9" fill="none" stroke="#142329" stroke-width="1.55" transform="rotate('+60*n+' 12 12)"/>').join('');
 if(name==='seeduplex')p='<path d="M3 15C3 5 13 0 21 4c1 10-4 17-14 17 8-5 11-10 12-15C14 11 9 15 3 15Z" fill="#207bff"/><path d="M2 18q9-2 16-11Q11 18 3 21Z" fill="#16b7ab"/>';
 if(name==='moss-live')p='<path d="M3 19V5l9 9 9-9v14M7 19v-4l5 5 5-5v4" stroke="#eb7b34" fill="none" stroke-width="2.6" stroke-linejoin="round"/>';
 if(name.startsWith('doubao-'))p='<path d="M3 12v2m4-7v10m5-14v18m5-15v11m4-7v4" stroke="#008ce7" stroke-width="3" stroke-linecap="round"/>';
 return '<svg viewBox="0 0 24 24" class="vendor" aria-hidden="true">'+p+'</svg>'
};

// All values and ranks come from the selected release. Filtering never changes ranks.
const data=JSON.parse($('results').textContent);
const {models,profileIds,caps,scores,capRanks,groups,raw,coverage,cards}=data;
const order=models.map((_,i)=>i).sort((a,b)=>scores[a][0]-scores[b][0]);
const views=['scores','inputs','raw','coverage'];
const groupIndex=new Map(groups.map((g,j)=>[g.name,j]));
const required=r=>r.role==='Main Value';
const cardFor=(j,i)=>cards[groups[j].benchmark_id+'/'+profileIds[i]+'.json'];
const comparison=(j,i)=>cardFor(j,i).groups[groups[j].id].comparison;
const byCap=c=>groups.map((g,j)=>j).filter(j=>c<0||caps[c]===groups[j].capability);
const capOf=j=>caps.indexOf(groups[j].capability);
const countBench=new Set(groups.map(g=>g.benchmark_id)).size;
let selected=order.slice(),sortKey=1,reverse=false,byBenchmark=false,transposed=false;
let filter={cap:-1,group:-1,role:'all',search:'',aligned:false},panelState=null;
const cap=c=>caps[c];
const share=c=>(100*data.capWeights[cap(c)])+'%';
const label=id=>({
 scores:'Overall Ranking',inputs:'Capability Rankings',
 raw:'Leaderboard Details',coverage:'Test Coverage'
})[id];
const nameTag=i=>'<span class="modelName">'+modelBadge(i)+'<span>'+esc(models[i])+'</span></span>';
const btn=(action,text,cls='',attrs='')=>'<button type="button" data-action="'+action+'" class="'+cls+'" '+attrs+'>'+text+'</button>';
const note=text=>'<div class="footnote">'+ic('info',15)+'<span>'+text+'</span></div>';
const quiet=t1=>'<span class="quiet">'+t1+'</span>';
const th=(text,cl='')=>'<th scope="col" class="'+cl+'">'+text+'</th>';
const rowHead=text=>'<th scope="row">'+text+'</th>';
const td=(text,cl='')=>'<td class="'+cl+'">'+text+'</td>';
const table=(head,body,cls,caption)=>'<div class="grid" role="region" tabindex="0" aria-label="'+esc(caption)+'"><table class="'+cls+'"><thead><tr>'+head+'</tr></thead><tbody>'+body+'</tbody></table></div>';
const sectionTitle=(id,text,action='')=>'<div class="cardHead"><h2 id="'+id+'-title">'+label(id)+'</h2><span class="cardNote">'+text+'</span><div class="actions">'+action+'</div></div>';
const rank=n=>'<span class="rank place'+n+'">'+n+'</span>';
const modelLabel='Model profile';
const profileLink=i=>btn('profile',nameTag(i),'profile','data-i="'+i+'"');
const title=s=>'title="'+esc(s)+'"';
const fixed=v=>Number(v).toFixed(2);
const numberFormat=new Intl.NumberFormat('en',{maximumFractionDigits:4,useGrouping:false});
const valueText=(r,v)=>r.scale==='Count'?String(Number(v)):(Number(v)!==0&&Math.abs(Number(v))<0.0001)?v:numberFormat.format(v);
const arrow=r=>r.direction==='Higher'?' ↑':r.direction==='Lower'?' ↓':'';
function metricNote(j,i,row){
 const d=cardFor(j,i),obs=d.observations?.[row];
 if(d.unavailable?.[row])return d.unavailable[row];
 if(obs)return (obs.estimated?'Estimated · ':'')+obs.count.toLocaleString('en')+' '+obs.unit+'. '+obs.method;
 return groups[j].inputs.includes(row)?comparison(j,i)||'':'';
}
function link(i,c,j,text,row=0){
 const info=[models[i],j>=0?groups[j].name:c>=0?cap(c):label('scores'),'View model settings'];
 const flag=j>=0?comparison(j,i):null;
 if(flag)info.push(flag);
 const scope=row?metricNote(j,i,row):'';
 if(scope)info.push(scope);
 const est=row&&cardFor(j,i).observations?.[row]?.estimated;
 const coverage=flag&&groups[j].id==='speech-fc'&&(!row||groups[j].inputs.includes(row));
 const badge=est?'Estimated':coverage?flag:'';
 return btn('score',text+(!row&&flag&&!badge?'<sup>*</sup>':''),'score',
  'data-i="'+i+'" data-c="'+c+'" data-j="'+j+'" data-row="'+row+'" '+title(info.join(' · ')))+
  (badge?'<small class="metricNote">'+esc(badge)+'</small>':'');
}
const groupLink=(j,i)=>link(i,capOf(j),j,groups[j].display[i]);
function header(){
 $('mast').innerHTML='<div class="frame head"><a class="brand" href="#mast"><i>'+ic('mark',25)+'</i>GigaCompass</a>'+
  '<span class="divider"></span><span class="product">Audio Evaluation Suite</span><div class="right">'+
  btn('method',ic('book',16)+'<span>Methodology</span>','method','aria-label="Methodology"')+
  btn('export',ic('download',16)+'Export'+ic('down',14),'primary')+'</div></div>';
 const meta=(icon,num,text)=>'<span>'+ic(icon,16)+(num?'<b>'+num+'</b> ':'')+text+'</span>';
 $('intro').innerHTML='<h1>Speech-to-Speech <em>Leaderboard</em></h1><div class="metadata">'+
  meta('box',models.length,'Model profiles')+meta('wave',caps.length,'Capabilities')+
  meta('inputs',countBench,'Benchmarks')+meta('data',groups.length,'Scored groups')+meta('cal','',data.snapshot)+'</div>';
 $('menu').innerHTML='<nav>'+views.map((id,k)=>'<a href="#'+id+'">'+ic(['cup','scores','raw','coverage'][k],17)+ '<span class="full">'+label(id)+'</span><span class="compact">'+['Overall','Rankings','Details','Coverage'][k]+'</span></a>').join('')+'</nav>'+
  btn('models',ic('filter',17)+'<span>Models</span><b>'+selected.length+'</b>'+ic('down',14),'outline models','aria-label="Filter models"');
 $('footer').innerHTML='<span>GigaCompass · S2S &nbsp; / &nbsp; '+data.snapshot+'</span><a href="#mast">Back to top'+ic('up',15)+'</a>';
}
function sortHeader(k,name,cls=''){
 const active=sortKey===k,asc=reverse===(k>=1);
 return '<th scope="col" class="'+cls+'" aria-sort="'+(active?(asc?'ascending':'descending'):'none')+'">'+
  btn('sort',name+'<i class="chevron">'+(active?ic(asc?'up':'down',13):'↕')+'</i>','','data-k="'+k+'"')+'</th>';
}
function overallOrder(){
 return selected.slice().sort((a,b)=>{
  const d=sortKey===-1?models[a].localeCompare(models[b]):sortKey<=1?scores[a][0]-scores[b][0]:
   capRanks[sortKey-2][a]-capRanks[sortKey-2][b];
  return reverse?-d:d;
 });
}
function overall(){
 const head=sortHeader(-1,modelLabel)+sortHeader(0,'Rank')+sortHeader(1,'Overall','accent')+
  caps.map((_,c)=>sortHeader(c+2,cap(c)+' <small>('+share(c)+')</small>')).join('');
 const body=overallOrder().map(i=>'<tr>'+rowHead(profileLink(i))+td(rank(scores[i][0]))+td(link(i,-1,-1,scores[i][1]),'accent')+
  caps.map((_,c)=>td(link(i,c,-1,scores[i][c+2]+'<small>#'+capRanks[c][i]+'</small>'),capRanks[c][i]===1?'best':'')).join('')+'</tr>').join('');
 $('scores').innerHTML=sectionTitle('scores','Weighted score out of 100',btn('method',ic('book',15)+'Scoring rules','minor'))+
  table(head,body,'overall',label('scores'))+note('Select a score for its benchmarks and model settings. # indicates the capability rank. Ranks always refer to the full leaderboard.');
}
function modelCols(ids){return ids.map(i=>th(profileLink(i))).join('')}
const tabs=(action,choices,k)=>'<div class="segments">'+choices.map((v,n)=>btn(action,v,'','data-k="'+n+'" aria-pressed="'+(n===k)+'"')).join('')+'</div>';
function individual(){
 const jump=caps.map((_,c)=>'<a href="#cap-'+c+'">'+ic('c'+c,16)+cap(c)+'</a>').join('');
 $('inputs').innerHTML=sectionTitle('inputs','Sorted by capability rank',tabs('orientation',['By model','By benchmark'],+byBenchmark))+
 '<div class="jump">'+jump+'</div>'+caps.map((_,c)=>{
  const ids=selected.slice().sort((a,b)=>capRanks[c][a]-capRanks[c][b]),js=byCap(c);
  const score=i=>link(i,c,-1,scores[i][c+2]),total='Score';
  const header=byBenchmark?th('Scored group')+modelCols(ids):
   th(modelLabel)+th('Rank')+th(total,'accent')+js.map(j=>th(esc(groups[j].name))).join('');
  const body=byBenchmark?
   '<tr class="accent">'+rowHead(total)+ids.map(i=>td(score(i)+' <small>#'+capRanks[c][i]+'</small>')).join('')+'</tr>'+
   js.map(j=>'<tr>'+rowHead(esc(groups[j].name))+ids.map(i=>td(groupLink(j,i))).join('')+'</tr>').join(''):
   ids.map(i=>'<tr>'+rowHead(profileLink(i))+td(rank(capRanks[c][i]))+td(score(i),'accent')+js.map(j=>td(groupLink(j,i))).join('')+'</tr>').join('');
  const flags=[...new Set(js.flatMap(j=>ids.map(i=>comparison(j,i))).filter(Boolean))];
  return '<section class="individual" id="cap-'+c+'"><h3>'+ic('c'+c,19)+cap(c)+quiet(share(c)+' of overall · '+js.length+' groups · weight per group '+groups[js[0]].weight)+'</h3>'+
   table(header,body,byBenchmark?'wide':'individualTable',cap(c))+(flags.length?note('* '+flags.join(' / ')+'. Select a marked score for details.'):'')+'</section>';
 }).join('');
}

function select(id,options,current,label){
 return '<select id="'+id+'" aria-label="'+esc(label)+'">'+options.map(([key,name])=>
  '<option value="'+key+'"'+(key===current?' selected':'')+'>'+esc(name)+'</option>').join('')+'</select>';
}
const roles=()=>[['all','All metrics'],['core','Scoring inputs'],['obs','Diagnostics']];
function details(){
 const cs=[[-1,'All capabilities'],...caps.map((_,c)=>[c,cap(c)])];
 const gs=[[-1,'All groups'],...byCap(filter.cap).map(j=>[j,groups[j].name])];
 const search='Find a benchmark, subset or metric';
 $('raw').innerHTML=sectionTitle('raw','<span id="counts" aria-live="polite"></span>',tabs('scale',['Raw','Aligned'],+filter.aligned))+
  '<div id="filters">'+select('cap',cs,filter.cap,cs[0][1])+select('group',gs,filter.group,gs[0][1])+(filter.aligned?'':select('role',roles(),filter.role,'Metric type'))+
  '<label class="search">'+ic('search',16)+'<input type="search" id="query" value="'+esc(filter.search)+'" placeholder="'+search+'" aria-label="'+search+'"></label>'+btn('clear','Reset','outline')+'</div>'+
  '<div id="detailTable"></div>';
 metricRows();
}
function visibleRows(){
 const query=filter.search.toLowerCase().trim();
 return raw.filter(r=>{
  const j=groupIndex.get(r.name);
  return (filter.cap===-1||capOf(j)===filter.cap)&&(filter.group===-1||j===filter.group)&&
   (filter.aligned?required(r):filter.role==='all'||(filter.role==='obs'?!required(r):required(r)))&&
   [r.name,r.inputs,r.rule].join(' ').toLowerCase().includes(query);
 });
}
function metricRows(){
 const rows=visibleRows(),align=filter.aligned;
 $('counts').textContent=rows.length+' / '+raw.length+' metrics';
 const head=th('Benchmark / subset')+th('Metric · scale')+modelCols(selected);
 const body=rows.map(r=>{
  const j=groupIndex.get(r.name);
  const info='<strong>'+esc(r.name)+'</strong><br>'+quiet(esc(r.inputs));
  const metric=esc(r.rule)+'<br>'+(required(r)?'<b class="tag">Core</b> ':quiet('Ref. '))+
   quiet(align?'0–100 ↑':esc(r.scale)+arrow(r));
  return '<tr>'+rowHead(info)+td(metric)+selected.map(i=>{
   const v=r.v[i];
   return td(v==null?quiet('—'):link(i,capOf(j),j,align?r.aligned[i]:esc(valueText(r,v)),r.row));
  }).join('')+'</tr>';
 }).join('');
 $('detailTable').innerHTML=body?table(head,body,'wide metrics',label('raw'))+
  note(align?'Scoring inputs only. Scale 0–1 values by 100, then subtract lower-is-better values from 100.':
    '↑ Higher is better, ↓ lower is better, — unavailable. Select a value for full precision, configuration and subset coverage.'):
  '<p class="empty">No metrics match. Try resetting the filters.</p>';
}
const coverLabels=()=>['Groups','Core inputs','Input availability',...caps.map((_,c)=>cap(c))];
function sampleSummary(j,i){
 const g=groups[j],d=cardFor(j,i),a=d.groups[g.id].sample_accounting;
 if(a.scope_status==='Not recorded')return a.scope_status;
 return a.scored+' / '+a.planned+' ('+fixed(a.coverage_percent)+'%) '+a.unit;
}
function coverageView(){
 const labels=coverLabels(),value=(i,k)=>link(i,k<3?-1:k-3,-1,coverage[i][k]);
 const head=transposed?th('Measure')+modelCols(selected):th(modelLabel)+labels.map((s,k)=>th(s,k===2?'accent':'')).join('');
 const body=transposed?labels.map((s,k)=>'<tr class="'+(k===2?'accent':'')+'">'+rowHead(s)+selected.map(i=>td(value(i,k))).join('')+'</tr>').join(''):
  selected.map(i=>'<tr>'+rowHead(profileLink(i))+labels.map((_,k)=>td(value(i,k),k===2?'accent':'')).join('')+'</tr>').join('');
 const detail=table(th('Scored group')+modelCols(selected),groups.map((g,j)=>'<tr>'+rowHead(esc(g.name))+
  selected.map(i=>td(link(i,capOf(j),j,g.coverage[i]))).join('')+'</tr>').join(''),'wide',label('coverage'));
 $('coverage').innerHTML=sectionTitle('coverage',groups.length+' groups · '+raw.filter(required).length+' required inputs',
  btn('transpose',ic('transpose',16)+'Transpose','outline','aria-pressed="'+transposed+'"'))+
  table(head,body,transposed?'wide':'cover',label('coverage'))+
  note('Input availability includes measured zeros. Sample counts refer to the ranked scope only. Select a cell to see eligibility, exclusions and the scoring denominator.')+
  '<h3>Scored / planned samples</h3>'+
  table(th('Scored group')+modelCols(selected),groups.map((g,j)=>'<tr>'+rowHead(esc(g.name))+
   selected.map(i=>td(link(i,capOf(j),j,sampleSummary(j,i)))).join('')+'</tr>').join(''),'wide','Scored and planned samples')+
  '<details><summary>Required inputs by scored group</summary>'+detail+'</details>';
}

const present=v=>v!=null&&v!=='';
function fieldsTable(obj,omit=[]){
 const entries=Object.entries(obj||{}).filter(([k,v])=>present(v)&&!omit.includes(k));
 if(!entries.length)return quiet('Not recorded');
 return '<dl>'+entries.map(([k,v])=>'<dt>'+esc(k.replaceAll('_',' '))+'</dt><dd>'+
  (typeof v==='object'?'<pre>'+esc(JSON.stringify(v,null,2))+'</pre>':esc(v))+'</dd>').join('')+'</dl>';
}
const subHead=s=>'<h3>'+esc(s)+'</h3>';
const list=notes=>notes.length?'<ul>'+notes.map(s=>'<li>'+esc(s)+'</li>').join('')+'</ul>':'';
const expand=(s,body,open=false)=>'<details'+(open?' open':'')+'><summary>'+esc(s)+'</summary>'+body+'</details>';
const groupRule=j=>groups[j].rule;
function overview(i,c){
 const tabs=[-1,...caps.keys()].map(k=>btn('choose-cap',k<0?'All':cap(k),'','data-c="'+k+'" aria-pressed="'+(c===k)+'"')).join('');
 const blocks=caps.map((_,k)=>{
  if(c>=0&&c!==k)return '';
  return '<h3>'+ic('c'+k,18)+cap(k)+' · '+scores[i][k+2]+' <small>#'+capRanks[k][i]+'</small></h3>'+
   byCap(k).map(j=>btn('choose-group','<span>'+esc(groups[j].name)+'</span>'+
    (comparison(j,i)?'<small>'+comparison(j,i)+'</small>':'')+'<b>'+groups[j].display[i]+'</b>'+ic('right',15),
    'item','data-j="'+j+'"')).join('');
 }).join('');
 return '<div class="summary">'+nameTag(i)+'<strong>'+scores[i][1]+' &nbsp; #'+scores[i][0]+'</strong></div>'+
  '<div class="switch">'+tabs+'</div>'+note('Choose a scored group to see model settings, scoring and sample coverage.')+blocks;
}
function subsets(d,j,row){
 // VoiceBench shares one profile file across three independently scored groups.
 const groupRows=raw.filter(r=>r.name===groups[j].name).map(r=>r.row);
 const sections=new Set(groupRows.map(n=>d.metrics[n]?.section));
 const match=([s,v])=>v.rows?.includes(row)||d.metrics[row]?.section===s;
 const entries=Object.entries(d.subsets).filter(([s,v])=>sections.has(s)||v.rows?.some(n=>groupRows.includes(n)));
 return entries.sort((a,b)=>Number(!!match(b))-Number(!!match(a))).map(entry=>{
  const [s,v]=entry;
  const count=present(v.scored)||present(v.planned)?
   (v.scored??'—')+' / '+(v.planned??'—')+(v.planned>0&&present(v.scored)?' · '+fixed(v.scored*100/v.planned)+'%':''):
   'Counts unavailable';
  const extra=Object.fromEntries(Object.entries(v).filter(([k])=>!['rows','scored','planned','scoring','coverage_percent'].includes(k)));
  const info=(v.scoring?fieldsTable(v.scoring):'')+(Object.keys(extra).some(k=>present(extra[k]))?fieldsTable(extra):'');
  const title=s+'   ·   '+count;
  return info?expand(title,info,!!match(entry)):'<div class="line">'+esc(title)+'</div>';
 }).join('');
}
function config(i,j,row){
 const g=groups[j],d=cardFor(j,i),m=d.metrics[row],flag=comparison(j,i);
 const choice=d.groups[g.id],ev=choice.evaluation,obs=d.observations?.[row];
 const account=choice.sample_accounting,[ranked,other]=g.subsetCoverage[i];
 const broader=['planned','collected_valid','scored'].some(k=>ev[k]!==account[k]);
 const samplesByScope=subHead('Ranked sample coverage')+fieldsTable(account,['ranked_subsets','scope_status'])+
  expand('Ranked subset coverage','<p>'+esc(ranked)+'</p>',true)+
  (other?expand('Diagnostic subset coverage','<p>'+esc(other)+'</p>'):'');
 const collection=broader?subHead('Full collection')+
  '<p>'+esc(ev.collected_valid+' / '+ev.planned+' valid '+ev.unit+'. Routing counts use this broader scope.')+'</p>'+
  (choice.collection_breakdown?fieldsTable(choice.collection_breakdown):''):'';
 const protocol=subHead('Scoring input and method')+fieldsTable(ev,['subsets','routing','unit','planned','collected_valid','scored'])+
  collection+(ev.routing?subHead(broader?'Routing counts · full collection':'Routing counts')+fieldsTable(ev.routing):'')+
  Object.entries(ev.subsets).map(([key,val])=>expand(key+(val.diagnostic?' · diagnostic':'')+' · '+val.scored+' / '+val.planned+' '+val.unit,
   fieldsTable(val,['overrides','routing'])+
   (val.routing?subHead('Routing counts')+fieldsTable(val.routing):'')+(val.overrides?subHead('Settings differing from group')+fieldsTable(val.overrides):''),key===m?.subset)).join('');
 const diagnostic=obs?subHead('Diagnostic details')+fieldsTable(obs,['inference'])+
  (obs.inference?expand('Diagnostic inference',fieldsTable(obs.inference),true):''):'';
 const notes=[...new Set([...(d.group_notes?.[g.id]||d.notes||[]),...Object.values(d.unavailable||{}),g.notes].filter(Boolean))];
 const heading='<div class="summary">'+nameTag(i)+'<strong>'+g.display[i]+' / 100</strong></div>'+
  '<p>'+cap(capOf(j))+' &nbsp; / &nbsp; <b>'+esc(g.name)+'</b> · Weight '+g.weight+'</p>';
 const focus=m?'<div class="highlight">'+esc(m.subset)+' · '+esc(m.metric)+'<br><b>'+esc(m.value??'Unavailable')+'</b> &nbsp; '+esc(m.scale)+'</div>':'';
 const special=flag?'<div class="alert">'+esc(flag)+list(notes)+'</div>':'';
 const components=(d.components||[]).map((part,k)=>{
  const hit=part.inputs.includes(row)||m?.component===k+1;
  const names=part.inputs.map(n=>raw[n-1].inputs).join(' / ');
  return expand(names+' · '+part.configuration.label,fieldsTable(part.configuration.settings)+(part.collection?fieldsTable(part.collection):''),hit||d.components.length>1);
 }).join('');
 const samples=subsets(d,j,row);
 const sampleSection=samples?subHead('Subsets · scored / planned')+samples:'';
 const hasSubset=!!m && Object.entries(d.subsets).some(([s,v])=>s===m.section||v.rows?.includes(row));
 const detail=row?metricNote(j,i,row):'';
 const scope=detail&&detail!==flag?'<div class="alert">'+esc(detail)+'</div>':'';
 return heading+focus+scope+diagnostic+special+'<p>'+esc(groupRule(j))+'</p>'+
  samplesByScope+
  (hasSubset?sampleSection:'')+subHead('Inference settings')+fieldsTable(choice.inference||d.inference)+components+protocol+
  (d.scoring?subHead('Scoring and judge')+fieldsTable(d.scoring,['rule']):'')+
  (hasSubset?'':sampleSection)+
  (!flag&&notes.length?subHead('Notes')+list(notes):'')+
  note('Only recorded parameters are shown. See JSON for missing fields. Service defaults have not been inferred.')+
  expand('Configuration preview · English labels','<pre>'+esc(JSON.stringify(d,null,2))+'</pre>')+
  btn('download-card',ic('download',16)+'Save original configuration JSON','primary save');
}

function methodology(){
 const rules=caps.map((name,c)=>expand(cap(c)+' · '+share(c),
  byCap(c).map(j=>'<p><b>'+esc(groups[j].name)+'</b> · '+groups[j].weight+'<br>'+esc(groupRule(j))+'</p>').join(''))).join('');
 return '<p>Release · '+data.frozenAt+' (UTC+8)</p>'+
  list(['Required inputs are aligned to 0–100. Lower-is-better inputs are reversed. Diagnostic rows do not contribute.',
   'Average the required inputs per group. Groups have equal weight within each capability. Multiply each capability score by the weight shown below and add the five products.',
   'Ranks come from the release. Totals and capability scores are displayed to two decimals. Filtering and sorting preserve ranks. * marks a protocol or configuration note.',
   ...data.rounding.map(r=>esc(r.model+' · '+r.group+' · '+r.mean_100+' → '+r.used_100)+' (rounded half up to two decimals before aggregation)')])+rules;
}
function filterPanel(){
 return order.map(i=>'<label class="choice"><input type="checkbox" value="'+i+'" '+(selected.includes(i)?'checked':'')+'>'+nameTag(i)+'</label>').join('')+
 '<div class="end">'+btn('all','Select all','outline')+btn('apply','Apply','primary')+'</div>';
}
function exportOptions(){
 return note('Exports include selected profiles. Details respect current filters and use source precision by default.')+
 views.map(id=>'<div class="choice"><b>'+label(id)+'</b>'+['CSV','JSON'].map(fmt=>btn('download',ic('download',14)+fmt,'outline','data-id="'+id+'" data-fmt="'+fmt+'"')).join('')+'</div>').join('');
}
function openPanel(type,i=-1,c=-1,j=-1,row=0){
 panelState={type,i,c,j,row};
 const titles={models:'Select profiles',method:'Scoring rules',export:'Export data',
  overview:'Scores and settings',config:'Model configuration'};
 const bodies={models:filterPanel,method:methodology,export:exportOptions,overview:()=>overview(i,c),config:()=>config(i,j,row)};
 $('panel-head').innerHTML=(type==='config'?btn('back',ic('back',19),'','aria-label="View capability"'):'')+
  '<h2 id="panel-title">'+titles[type]+'</h2>'+btn('close',ic('close',21),'','aria-label="Close"');
 $('content').innerHTML=bodies[type]();
 $('panel').className=type;
 if(!$('panel').open)$('panel').showModal();
 $('panel').scrollTop=0;
 $('panel-head').lastElementChild.focus({preventScroll:true});
}
function saveFile(name,text,mime){
 const a=document.createElement('a');
 a.href=URL.createObjectURL(new Blob([text],{type:mime+';charset=utf-8'}));
 a.download=name; a.click();
 setTimeout(()=>URL.revokeObjectURL(a.href),30000);
}
function exportData(id,fmt){
 let head,rows;
 if(id==='scores'){
  head=['Model','Rank','Overall',...caps,...caps.map(s=>s+' rank')];
  rows=overallOrder().map(i=>[models[i],...scores[i],...capRanks.map(r=>r[i])]);
 }else if(id==='inputs'){
  head=['Capability','Model','Rank','Score','Benchmark','Weight','Group score','Comparison'];
  rows=groups.flatMap((g,j)=>{
   const c=capOf(j);
   return selected.map(i=>[g.capability,models[i],capRanks[c][i],scores[i][c+2],g.name,g.weight,g.v[i],comparison(j,i)||'']);
  });
 }else if(id==='raw'){
  const convert=filter.aligned;
  head=['Capability','Benchmark','Subset','Metric','Scale','Direction','Role',...selected.map(i=>models[i]),'Metric notes'];
  rows=visibleRows().map(r=>[groups[groupIndex.get(r.name)].capability,r.name,r.inputs,r.rule,
   convert?'0–100':r.scale,convert?'Higher':r.direction,required(r)?'Main Value':'Diagnostic',
   ...selected.map(i=>convert&&r.v[i]!=null?r.aligned[i]:r.v[i]),
   selected.flatMap(i=>{
    const s=metricNote(groupIndex.get(r.name),i,r.row);
    return s?[models[i]+' · '+s]:[];
   }).join(' | ')]);
 }else{
  head=['Model','Scored groups','Core inputs','Input availability',...caps,
   ...groups.map(g=>g.name+' · core inputs'),...groups.map(g=>g.name+' · scored / planned'),
   ...groups.flatMap(g=>['ranked','diagnostic'].map(s=>g.name+' · '+s+' subset coverage'))];
  rows=selected.map(i=>[models[i],...coverage[i],...groups.map(g=>g.coverage[i]),...groups.map((_,j)=>sampleSummary(j,i)),
   ...groups.flatMap(g=>g.subsetCoverage[i])]);
 }
 const base='GigaCompass-'+data.snapshot+'-'+id;
 if(fmt==='CSV'){
  const quote=x=>'"'+String(x??'').replaceAll('"','""')+'"';
  saveFile(base+'.csv','\ufeff'+[head,...rows].map(r=>r.map(quote).join(',')).join('\r\n'),'text/csv');
 }else saveFile(base+'.json',JSON.stringify({snapshot:data.snapshot,columns:head,rows},null,2),'application/json');
}
function active(){
 const position=$('menu').getBoundingClientRect().height+36;
 let current=views.filter(id=>$(id).getBoundingClientRect().top<=position).pop()||views[0];
 if(innerHeight+scrollY>=document.documentElement.scrollHeight-2)current='coverage';
 const a=document.querySelector('nav a[href="#'+current+'"]');
 if(!a||a.hasAttribute('aria-current'))return;
 all('nav a').forEach(x=>x.removeAttribute('aria-current'));
 a.setAttribute('aria-current','location');
 const nav=a.parentNode;
 if(a.offsetLeft<nav.scrollLeft||a.offsetLeft+a.offsetWidth>nav.scrollLeft+nav.clientWidth)nav.scrollLeft=a.offsetLeft-8;
}
function render(){
 header();overall();individual();details();coverageView();active();
}
document.addEventListener('click',event=>{
 const b=event.target.closest('[data-action]');
 if(!b)return;
 const {action,i,c,j,k,row,id,fmt}=b.dataset;
 const s=panelState;
 switch(action){
  case 'models':case 'method':case 'export':openPanel(action);break;
  case 'close':$('panel').close();break;
  case 'all':all('.choice input').forEach(el=>el.checked=true);$('content').querySelector('[data-action=apply]').disabled=false;break;
  case 'apply':{
   const anchor=views.find(id=>$(id).getBoundingClientRect().bottom>100);
   const y=anchor?$(anchor).getBoundingClientRect().top:0;
   selected=all('.choice input:checked').map(x=>Number(x.value));
   $('panel').close();render();
   if(anchor)scrollBy(0,$(anchor).getBoundingClientRect().top-y);
   break;
  }
  case 'sort': reverse=sortKey===+k?!reverse:false;sortKey=+k;overall();break;
  case 'score':openPanel(+j<0?'overview':'config',+i,+c,+j,+row);break;
  case 'profile':openPanel('overview',+i);break;
  case 'choose-group':openPanel('config',s.i,s.c,+j);break;
  case 'back':openPanel('overview',s.i,s.c);break;
  case 'choose-cap':openPanel('overview',s.i,+c);break;
  case 'orientation':byBenchmark=!!+k;individual();break;
  case 'transpose':transposed=!transposed;coverageView();break;
  case 'scale':filter.aligned=!!+k;details();break;
  case 'clear':filter={cap:-1,group:-1,role:'all',search:'',aligned:false};details();break;
  case 'download':exportData(id,fmt);break;
  case 'download-card':saveFile(data.snapshot+'-'+groups[s.j].benchmark_id+'-'+profileIds[s.i]+'.json',JSON.stringify(cardFor(s.j,s.i),null,2),'application/json');break;
 }
});
$('panel').addEventListener('click',event=>{
 if(event.target===$('panel')&&event.clientX<$('panel').getBoundingClientRect().left)$('panel').close();
});
document.addEventListener('change',event=>{
 const el=event.target;
 if(el.matches('.choice input'))$('content').querySelector('[data-action=apply]').disabled=!document.querySelector('.choice input:checked');
 if(el.id==='cap'){filter.cap=+el.value;filter.group=-1;details()}
 if(el.id==='group'){filter.group=+el.value;metricRows()}
 if(el.id==='role'){filter.role=el.value;metricRows()}
});
document.addEventListener('input',event=>{
 if(event.target.id==='query'){filter.search=event.target.value;metricRows()}
});
window.addEventListener('scroll',active,{passive:true});
window.addEventListener('resize',active);
heroArt();
render();
