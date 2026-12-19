(async()=>{
 if(window.syncStarted)return;
 window.syncStarted=true;
 window.syncState='waiting';
 const sleep=ms=>new Promise(resolve=>setTimeout(resolve,ms));
 const tabs=()=>[...document.querySelectorAll('button[data-tabid]')].filter(b=>b.closest('.mb-4')&&!b.closest('.mb-6'));
 let db;
 try{
  for(let i=0;i<60&&!tabs().length;i++)await sleep(300);
  const ids=[...new Set(tabs().map(b=>b.dataset.tabid).filter(Boolean))];
  if(!ids.length)throw Error();
  window.eventCount=ids.length;
  db=await new Promise((resolve,reject)=>{
   const q=indexedDB.open('portal-sscasn');
   q.onupgradeneeded=()=>q.transaction.abort();
   q.onerror=q.onblocked=reject;
   q.onsuccess=()=>resolve(q.result)
  });
  const read=id=>new Promise((resolve,reject)=>{
   const q=db.transaction('kv').objectStore('kv').get('formasi-cache:'+id);
   q.onerror=reject;
   q.onsuccess=()=>resolve(q.result)
  });
  window.catalogParts=[];
  for(const id of ids){
   const button=tabs().find(b=>b.dataset.tabid===id);
   if(!button)throw Error();
   if(button.getAttribute('aria-pressed')!=='true')button.click();
   let ready=false;
   for(let i=0;i<45;i++){
    await sleep(i===0?350:650);
    // Avoid repeatedly parsing a large expired cache while the portal refreshes it.
    const raw=await read(id);
    if(!raw)continue;
    const stamp=raw.match(/"fetchedAt"\s*:\s*(\d+)\s*}\s*$/);
    if(stamp&&Date.now()-Number(stamp[1])>=900000)continue;
    const part=JSON.parse(raw);
    if(!Number.isFinite(part.fetchedAt)||Date.now()-part.fetchedAt>=900000)continue;
    if(!Array.isArray(part.data))throw Error();
    window.catalogParts.push(raw);
    ready=true;break
   }
   if(!ready)throw Error()
  }
  window.syncState='ready'
 }catch{window.syncState='failed'}
 finally{if(db)db.close()}
})()
