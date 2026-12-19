(async r=>{
 const pause=ms=>new Promise(ok=>setTimeout(ok,ms));
 const norm=s=>String(s??'').replace(/\s+/g,' ').trim().toLowerCase();
 const same=(a,b)=>!!norm(a)&&norm(a)===norm(b);
 const all=(s,parent=document)=>Array.from(parent.querySelectorAll(s));
 const wait=async(fn,tries=40)=>{
  for(let i=0;i<tries;i++){
   if(window.lookupCancelled)throw Error();
   const v=fn();if(v)return v;
   await pause(200)
  }
  throw Error()
 };
 const tabs=()=>all('button[data-tabid]');
 const label=b=>b.getAttribute('aria-label')||b.textContent;
 const select=async b=>{
  if(b.getAttribute('aria-pressed')!=='true'){b.click();await pause(450)}
 };
 async function field(id,value){
  if(!value)return;
  const input=await wait(()=>document.getElementById('filter-'+id));
  input.focus();
  Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(input,value);
  input.dispatchEvent(new Event('input',{bubbles:true}));
  const option=await wait(()=>all('li',input.parentElement.parentElement).find(li=>same(li.textContent,value)),12);
  option.click();input.blur();await pause(170);
  if(!same(input.value,value))throw Error()
 }
 try{
  window.lookupStatus='working';
  const event=await wait(()=>tabs().find(b=>same(b.dataset.tabid,r.event_id)||same(label(b),r.nama_event)),80);
  await select(event);
  const sub= /casn nasional/i.test(r.nama_event)||r.jenis_pengadaan==='Sekolah Kedinasan'?r.instansi:r.jenis_pengadaan;
  if(sub){
   const find=()=>tabs().find(b=>same(b.dataset.tabid,sub)||same(label(b),sub));
   await wait(()=>find()||tabs().some(b=>b.closest('.mb-6')));
   for(let n=0;!find()&&n<30;n++){
    const next=document.querySelector('button[aria-label="Halaman berikutnya"]:not(:disabled)');
    if(!next)break;
    next.click();await pause(400);
    if(window.lookupCancelled)throw Error()
   }
   await select(await wait(find,12))
  }
  await field('nama-jabatan',r.nama_jabatan);
  await field('lokasi-formasi',r.lokasi_formasi);
  await field('jenis-formasi',r.jenis_formasi);
  const search=await wait(()=>all('button').find(b=>same(b.textContent,'CARI')&&!b.disabled));
  search.click();await pause(450);
  const cards=await wait(()=>{
   const buttons=all('button').filter(b=>same(b.querySelector('h3')?.textContent,r.nama_jabatan)&&same(b.querySelector('p')?.textContent,r.instansi));
   return buttons.length?buttons:null
  });
  const exact=cards.filter(b=>[r.lokasi_formasi,r.jenis_formasi,r.nama_event].filter(Boolean).every(v=>all('span',b).some(s=>same(s.textContent,v))));
  if(exact.length!==1)throw Error();
  exact[0].scrollIntoView({block:'center'});exact[0].click();
  window.lookupStatus='opened'
 }catch{window.lookupStatus='manual'}
})
