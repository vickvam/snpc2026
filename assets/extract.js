(()=>{
  window.__lacak='';
  const req=indexedDB.open('portal-sscasn');
  req.onupgradeneeded=()=>req.transaction.abort();
  req.onsuccess=()=>{
    const db=req.result, batches=[];
    const cursor=db.transaction('kv').objectStore('kv').openCursor(IDBKeyRange.bound('formasi-cache:','formasi-cache:\uffff'));
    cursor.onsuccess=()=>{
      const row=cursor.result;
      if(!row){
        db.close();
        if(batches.length) window.__lacak=JSON.stringify(batches);
        return;
      }
      try{
        const {data,fetchedAt}=JSON.parse(row.value);
        if(Array.isArray(data)&&data.length)batches.push({data,fetchedAt});
      }catch{}
      row.continue();
    };
  };
})()
