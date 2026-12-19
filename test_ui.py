import os
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME'))
 t=b.new_page(viewport={'width':320,'height':600})
 errors=[]
 t.on('pageerror',lambda e:errors.append(str(e)))
 t.set_default_timeout(2600)
 t.goto(Path('assets/index.html').resolve().as_uri())
 t.wait_for_timeout(300)
 t.evaluate("""()=>{function sample(){load({source:'Simulasi',data:['Analis Kebijakan','Pranata Komputer','Arsiparis'].map((nama_jabatan,i)=>({nama_jabatan,instansi:['Dinas Contoh','Badan Contoh','Dinas Contoh'][i],lokasi_formasi:['Bandung','Jakarta','Bogor'][i],nama_pendidikan:['S-1 Administrasi Publik | S-1 Hukum','S-1 Informatika / S-1 Sistem Informasi','D-III Kearsipan | D-III Administrasi | S-1 Sejarah'][i],jumlah:[4,8,2][i],usia_min:18,usia_max:35,penghasilan_min:[3500000,5500000,4200000][i],penghasilan_max:[6400000,8100000,6700000][i],jenis_formasi:'Umum',jenis_pengadaan:'CPNS',nama_event:i===0?'Seleksi PPPK':'Seleksi CPNS',persyaratan:[{nama:'Ijazah',mandatory:1},{nama:'Transkrip nilai',mandatory:1}]}))})};sample()}""")
 t.get_by_text('Seleksi CPNS',exact=False).click()
 assert t.locator('article').count()==2
 t.get_by_text('Filter',exact=True).click()
 assert t.locator('#major').is_disabled()
 for w in (320,360,390,430):
  t.set_viewport_size({'width':w,'height':600})
  assert t.evaluate("Array.from(document.querySelectorAll('.actions button')).every(b=>b.scrollWidth<=b.clientWidth && b.getBoundingClientRect().bottom<=innerHeight && b.getBoundingClientRect().right<=innerWidth)")
 t.locator('#level').click()
 t.fill('#find','d3')
 t.get_by_text('D-III',exact=True).click()
 t.locator('#major').click()
 assert 'Sejarah' not in t.inner_text('#choices')
 assert 'Kearsipan' in t.inner_text('#choices')
 t.fill('#find','arsip')
 t.get_by_text('Kearsipan',exact=True).click()
 t.get_by_text('Terapkan',exact=True).click()
 assert t.locator('article').count()==1
 t.locator('article').click()
 t.locator('[type=checkbox]').first.check()
 t.evaluate('hide();go(1)')
 assert '1 dari 2' in t.inner_text('main')
 t.evaluate('go(0);filterBox()')
 t.locator('#level').click()
 t.get_by_text('S-1',exact=True).click()
 assert t.evaluate('!draft.major')
 t.get_by_text('Reset',exact=True).click()
 assert t.locator('article').count()==2
 t.evaluate('restore()')
 t.wait_for_timeout(200)
 t.evaluate("""async()=>{let q=indexedDB.open('portal-sscasn',1);q.onupgradeneeded=()=>q.result.createObjectStore('kv');await new Promise(ok=>q.onsuccess=ok);let tx=q.result.transaction('kv','readwrite');tx.objectStore('kv').put(JSON.stringify({fetchedAt:Date.now(),data:[{nama_jabatan:'Test',instansi:'Badan Pusat Statistik',nama_event:'Seleksi uji'}]}),'formasi-cache:abc');await new Promise(ok=>tx.oncomplete=ok)}""")
 t.evaluate("""()=>{document.body.insertAdjacentHTML('beforeend','<div class="mb-4"><button data-tabid="abc" aria-pressed="true"></button><button data-tabid="second"></button></div>');
 document.querySelector('[data-tabid=second]').onclick=()=>{
 let q=indexedDB.open('portal-sscasn');q.onsuccess=()=>q.result.transaction('kv','readwrite').objectStore('kv').put(JSON.stringify({data:[{nama_jabatan:'Test kedua',nama_event:'Uji kedua',instansi:'Kementerian'}],fetchedAt:Date.now()}),'formasi-cache:second')
 };beginRefresh()}""")
 t.evaluate(Path('assets/extract.js').read_text())
 t.wait_for_function("window.syncState==='ready'")
 t.evaluate("""()=>{for(const raw of window.catalogParts){acceptChunk(raw.slice(0,30),false);acceptChunk(raw.slice(30),true)}finishRefresh()}""")
 t.locator('.landing .syncInfo').get_by_text('100%',exact=True).wait_for()
 assert t.evaluate('rows.length===2&&!syncing')
 t.evaluate('beginRefresh();refreshFailed()')
 assert t.evaluate('rows.length')==2
 t.locator('.event').first.click()
 t.wait_for_selector('article h3')
 t.reload()
 t.locator('.event').first.click()
 t.wait_for_selector('article h3')
 print(t.inner_text('main'))
 assert not errors,errors
 t.set_viewport_size({'width':320,'height':670})
 t.evaluate("""load({source:'Simulasi',data:['S-3','D-IV','D-III','S-1','SMA','D-I','D-II','S-2'].map((d,i)=>({nama_jabatan:'Analis '+i,instansi:'Badan Pusat Statistik',nama_event:'Uji',jumlah:5,nama_pendidikan:d+' Contoh',usia_min:18,usia_max:35,penghasilan_min:i===1?'Rp3.000.000':i===2?4000000:null,penghasilan_max:i===1?'9.500.000':i===2?8500000:i===0?99000000:null,persyaratan:[{nama:'Ijazah',mandatory:1},{nama:'Sertifikat',mandatory:0},{nama:'Lampiran',wajib_label:'Tidak wajib'}]}))});choose(0)""")
 assert t.evaluate("values('level')")==['S-3','S-2','S-1','D-IV','D-III','D-II','D-I','SMA']
 for mode,expected in [('Gaji minimum tertinggi','Analis 2'),('Gaji minimum terendah','Analis 1')]:
  t.get_by_text('Filter',exact=True).click()
  t.locator('#sort').click()
  t.locator('#choices').get_by_text(mode,exact=True).click()
  t.get_by_text('Terapkan',exact=True).click()
  assert t.locator('article h3').first.inner_text()==expected
  assert t.locator('article .pay').last.inner_text().endswith('Belum tercantum')
 t.locator('article').first.click()
 assert t.locator('.sheet .must').inner_text()=='Wajib'
 assert t.locator('.sheet .optional').count()==2
 assert 'Rp3.000.000 – Rp9.500.000' in t.locator('.sheet .pay').inner_text()
 assert '18 – 35 tahun' in t.locator('.sheet .age').inner_text()
 assert t.evaluate("document.querySelector('.sheet').scrollWidth<=innerWidth")
 assert not errors,errors
 t.evaluate("""hide();load({source:'Simulasi',data:['D-III Akuntansi | S-1 Manajemen','D-III Teknik','S-1 Informatika'].map((nama_pendidikan,i)=>({nama_pendidikan,nama_jabatan:'Jabatan '+i,instansi:'Instansi '+i,nama_event:'Uji',lokasi_formasi:'Kota '+i,jenis_pengadaan:'Seleksi '+i,jenis_formasi:'Jenis '+i,jumlah:i+2,persyaratan:[{nama:'Dokumen '+i}]}))});choose(0);filterBox()""")
 def select(key,value):
  t.locator('#'+key).click()
  t.locator('#choices button').filter(has_text=value).click()
 select('level','D-III')
 for k,prefix in [('instansi','Instansi'),('lokasi_formasi','Kota'),('jenis_pengadaan','Seleksi'),('jenis_formasi','Jenis'),('doc','Dokumen')]:
  assert t.evaluate('key=>values(key)',k)==[prefix+' 0',prefix+' 1']
 assert t.evaluate("values('min')")==['2','3']
 assert t.evaluate("values('major')")==['Akuntansi','Teknik']
 select('major','Teknik')
 assert t.evaluate("values('instansi')")==['Instansi 1']
 select('instansi','Instansi 1')
 select('lokasi_formasi','Kota 1')
 select('level','S-1')
 assert t.evaluate('draft')=={'level':'S-1'}
 assert t.evaluate("values('instansi')")==['Instansi 0','Instansi 2']
 t.get_by_text('Terapkan',exact=True).click()
 assert t.locator('article').count()==2
 assert not errors,errors
 assert t.locator('article .external').count()==0
 t.locator('article h3').first.click()
 assert t.locator('.sheet .external').count()==0
 assert not errors,errors
 t.evaluate("""hide();load({source:'Simulasi',data:Array.from({length:21},(_,i)=>({nama_jabatan:'Analis',instansi:'Badan Intelijen Negara',nama_event:'CASN Nasional 2026',event_id:'evt',jenis_formasi:'Umum',lokasi_formasi:'Unit '+i}))});choose(0)""")
 assert t.locator('article').count()==20
 t.locator('.pager [aria-label="Selanjutnya"]').last.click()
 assert t.locator('article').count()==1
 assert 'Unit 20' in t.locator('article').inner_text()
 t.locator('article h3').click()
 assert 'Unit 20' in t.locator('.sheet').inner_text()
 t.evaluate('hide()')
 t.locator('.pager [aria-label="Sebelumnya"]').first.click()
 assert t.locator('article').count()==20
 t.evaluate("""load({source:'SSCASN',data:Array.from({length:35},(_,i)=>({nama_jabatan:'Analis',instansi:'Badan Intelijen Negara dan Nama Instansi yang Sangat Panjang '+i,nama_event:'Seleksi CASN Nasional 2026 Pemenuhan SDM PHTC dan Sektor Prioritas Nasional untuk Masyarakat',event_id:'evt',jenis_formasi:'Umum',lokasi_formasi:'Unit '+i}))});choose(0)""")
 for width in [320,360,390,430]:
  t.set_viewport_size({'width':width,'height':760})
  assert t.evaluate("""()=>{const b=document.querySelector('.current .right'),r=document.createRange();r.selectNodeContents(b);return r.getClientRects().length===1&&b.getBoundingClientRect().right<=innerWidth}""")
  t.get_by_text('Filter',exact=True).click()
  t.locator('#instansi').click()
  t.fill('#find','intelijen')
  t.set_viewport_size({'width':width,'height':285})
  t.wait_for_timeout(120)
  assert t.evaluate("""()=>{let input=document.querySelector('#find').getBoundingClientRect(),list=document.querySelector('#choices').getBoundingClientRect(),b=[...document.querySelectorAll('#choices button')];return list.top>input.bottom&&list.bottom<=innerHeight+1&&list.height>80&&b.length===36&&b.every((x,i)=>x.scrollWidth<=x.clientWidth+1&&(!i||x.getBoundingClientRect().top>=b[i-1].getBoundingClientRect().bottom-1))}""")
  t.locator('#choices button').last.click()
  t.evaluate('hide()')
 t.set_viewport_size({'width':360,'height':720})
 assert t.locator('article .external').count()==0
 t.get_by_text('Lihat detail',exact=True).first.click()
 assert 'Unit 0' in t.inner_text('.sheet')
 assert 'Lihat formasi SSCASN' not in t.inner_text('body')
 assert 'Buka situs SSCASN' not in t.inner_text('body')
 assert t.locator('.register').is_visible()
 assert not errors,errors
 t.evaluate("""hide();load({source:'Simulasi',data:[
 'S-1 AKUNTANSI | D-IV AKUNTANSI | S1 Akuntansi',
 'S-1 HUKUM | S-1 AKUNTANSI',
 'D-IV AKUNTANSI | S-1 SISTEM INFORMASI | S-1 TEKNIK INFORMATIKA | S-1 AKUNTANSI | S-1 ILMU EKONOMI | S-1 EKONOMI | S-1 MANAJEMEN | S-1 HUKUM | S-1 EKONOMI PEMBANGUNAN | S-1 TEKNOLOGI INFORMASI | S-1 ADMINISTRASI PUBLIK | S-1 ILMU HUKUM | S-1 ILMU PEMERINTAHAN',
 'S-1 SEMUA JURUSAN','S-1 HUKUM','S-1 AKUNTANSI | D-III TEKNIK','S-1 AKUNTANSI | S1 Akuntansi','D-IV AKUNTANSI','D-IV AKUNTANSI | S-1 AKUNTANSI | S-1 HUKUM'
 ].map((nama_pendidikan,i)=>({nama_pendidikan,nama_jabatan:'Analis '+i,instansi:'Instansi '+i,nama_event:'Seleksi CASN Nasional 2026',jenis_formasi:'UMUM',jenis_pengadaan:'CPNS',jobdesc:'Melakukan penelaahan teknis kebijakan.'}))});choose(0);filterBox()""")
 assert t.locator('#cap').is_disabled()
 select('level','S-1')
 select('major','AKUNTANSI')
 assert t.evaluate('pool.map(r=>majorCount(r)===Infinity?-1:majorCount(r))')==[2,2,13,-1,1,2,1,1,3]
 select('cap','Hanya 1 jurusan')
 assert t.evaluate("values('instansi')")==['Instansi 6']
 t.get_by_text('Terapkan',exact=True).click()
 assert t.locator('article').count()==1
 t.evaluate('filterBox()')
 select('cap','Maksimal 2 jurusan')
 t.get_by_text('Terapkan',exact=True).click()
 assert t.locator('article h3').all_text_contents()==['Analis 0','Analis 1','Analis 5','Analis 6']
 t.evaluate('filterBox()')
 select('cap','Semua')
 t.get_by_text('Terapkan',exact=True).click()
 assert t.locator('article').count()==7
 t.get_by_text('Analis 2',exact=True).click()
 assert t.locator('.details .majorCount').inner_text()=='13 jurusan'
 assert t.locator('.qualifications li').count()==13
 assert 'S-1 AKUNTANSI' in t.locator('.chosen').inner_text()
 assert t.evaluate("document.querySelector('.sheet').scrollWidth<=innerWidth")
 t.evaluate("hide();filterBox()")
 select('cap','Hanya 1 jurusan')
 select('level','D-IV')
 assert t.evaluate("!draft.cap&&!draft.major")
 assert not errors,errors
 t.evaluate("draft={level:'S-1',major:'AKUNTANSI'};showFields()")
 t.locator('#cap').click()
 assert t.evaluate('options.map(capNumber)')==[1,2,3,13]
 assert t.locator('#choices button').nth(3).inner_text().endswith('5 hasil')
 t.fill('#find','3')
 t.press('#find','Enter')
 t.get_by_text('Terapkan',exact=True).click()
 assert t.locator('article').count()==5
 t.evaluate("filterBox()")
 t.locator('#cap').click()
 t.fill('#find','0')
 assert t.locator('#choices .capBadge').count()==1
 t.fill('#find','13')
 t.locator('#choices button').first.click()
 select('sort','Jurusan paling sedikit')
 t.get_by_text('Terapkan',exact=True).click()
 assert t.evaluate('visible.map(majorCount)')==[1,2,2,2,3,13]
 t.evaluate("""load({source:'Simulasi',data:Array.from({length:111},(_,j)=>({nama_jabatan:'Tes '+j,instansi:'Uji',nama_pendidikan:Array.from({length:j+1},(_,i)=>'S-1 Bidang '+i).join(' | ')}))});choose(0);filterBox();draft={level:'S-1',major:'Bidang 0'};showFields()""")
 t.locator('#cap').click()
 for n in (101,112):
  t.evaluate("el('choices').scrollTop=el('choices').scrollHeight")
  t.wait_for_function("n=>document.querySelectorAll('#choices button').length===n",arg=n)
 t.fill('#find','200')
 t.press('#find','Enter')
 t.get_by_text('Terapkan',exact=True).click()
 assert t.evaluate('visible.length')==111
 assert not errors,errors
 t.evaluate("""load({source:'Simulasi',data:Array.from({length:907},(_,i)=>{
 const n=i<904?2:i===904?22:i===905?27:24;
 return {nama_jabatan:'Tes '+i,instansi:i===905?'Instansi B':'Instansi A',nama_pendidikan:[i===906?'S-1 Hukum':'S-1 Akuntansi',...Array.from({length:n-1},(_,j)=>'S-1 Bidang '+j)].join(' | ')}
 })});choose(0);filterBox();draft={level:'S-1',major:'Akuntansi'};showFields()""")
 t.locator('#cap').click()
 assert t.evaluate('options.map(capNumber)')==[2,22,27]
 assert t.evaluate('[...counts.entries()].sort((a,b)=>a[0]-b[0])')==[[2,904],[22,905],[27,906]]
 t.fill('#find','26')
 assert t.evaluate('found.map(capNumber)')==[22]
 t.press('#find','Enter')
 t.get_by_text('Terapkan',exact=True).click()
 assert t.evaluate('visible.length')==905
 t.evaluate("filterBox();draft.instansi='Instansi A'")
 assert t.evaluate("values('cap').map(capNumber)")==[2,22]
 t.evaluate("delete draft.instansi;showFields()")
 select('major','Hukum')
 assert t.evaluate("!draft.cap&&values('cap').join()==='Maksimal 24 jurusan'")
 assert not errors,errors
 t.evaluate('hide();draft={};filters={};render()')
 t.set_viewport_size({'width':320,'height':680})
 assert t.locator('.pager').count()==2
 assert t.evaluate("document.body.scrollWidth<=innerWidth")
 t.evaluate('scrollTo(0,0)')
 t.locator('.pager [aria-label="Halaman 2"]').first.click()
 assert t.evaluate('currentPage===2 && scrollY===0')
 t.evaluate('scrollTo(0,document.body.scrollHeight)')
 y=t.locator('.pages').last.bounding_box()['y']
 t.locator('.pager [aria-label="Selanjutnya"]').last.click()
 assert t.evaluate('currentPage')==3 and abs(t.locator('.pages').last.bounding_box()['y']-y)<2
 t.evaluate('scrollTo(0,35)')
 t.locator('.jump input').first.fill('46')
 assert t.locator('.jump button').count()==0
 t.locator('.jump input').first.press('Enter')
 assert t.evaluate('scrollY')==35
 assert t.locator('article').count()==7
 assert t.locator('article h3').first.inner_text()=='Tes 900'
 t.evaluate("filterBox()")
 select('sort','Jabatan Z–A')
 t.get_by_text('Terapkan',exact=True).click()
 assert t.locator('article h3').first.inner_text()=='Tes 906'
 assert t.evaluate('currentPage')==1
 t.evaluate("filterBox()")
 select('sort','Jurusan paling banyak')
 t.get_by_text('Terapkan',exact=True).click()
 assert t.evaluate('visible.slice(0,4).map(majorCount)')==[27,24,22,2]
 t.fill('#q','Tes 905')
 assert t.locator('article').count()==1 and t.locator('.pager').count()==0
 assert not errors,errors
 t.evaluate("""load({date:Date.now(),source:'SSCASN',data:['Seleksi CASN Nasional 2026','Seleksi Sekolah Kedinasan 2026','Seleksi PPPK Tenaga Kesehatan dan Guru 2026'].map((nama_event,i)=>({nama_event,instansi:'Instansi',nama_jabatan:'Analis',event_id:i}))});beginRefresh();syncProgress(1,3,0,0)""")
 for w,h in [(390,840),(360,720),(320,640)]:
  t.set_viewport_size({'width':w,'height':h})
  assert t.evaluate("document.querySelector('.art').getBoundingClientRect().bottom < document.querySelector('.landing .syncInfo').getBoundingClientRect().top")
  assert t.evaluate("document.body.scrollHeight<=innerHeight && document.querySelector('.landing~.event:last-child').getBoundingClientRect().bottom<=document.querySelector('nav').getBoundingClientRect().top")
 t.evaluate('sync()')
 assert t.locator('#retry').is_hidden()
 assert 'Impor JSON' not in t.inner_text('body') and 'Lihat simulasi' not in t.inner_text('body')
 assert '18%' in t.locator('.syncPanel').inner_text()
 t.evaluate("hide();choose(-1);visible=Array(28683);currentPage=1435;el('list').innerHTML=pager()")
 for w in [320,360,390]:
  t.set_viewport_size({'width':w,'height':640})
  assert t.evaluate("document.querySelector('.pages').offsetHeight<=36 && document.body.scrollWidth<=innerWidth")
 assert not errors,errors
 t.evaluate("""load({source:'SSCASN',data:Array.from({length:28683},(_,i)=>({nama_jabatan:'Analis '+i,instansi:'Kementerian',nama_event:'Seleksi CASN Nasional 2026',event_id:'evt',jenis_formasi:'Umum',lokasi_formasi:'Unit '+i}))});choose(0)""")
 assert t.locator('#toTop').is_hidden()
 for size in (5,10,20,50,100):
  t.select_option('#sizeChoice',str(size))
  assert t.locator('article').count()==size
  assert t.evaluate('pageCount()')==(28683+size-1)//size
  assert t.evaluate('document.body.scrollWidth<=innerWidth')
 t.select_option('#sizeChoice','0')
 assert t.evaluate("pageCount()===1 && visible.length===28683 && localStorage.pageSize==='0'")
 assert t.locator('.pager').count()==0
 t.evaluate('scrollTo(0,document.body.scrollHeight)')
 t.locator('article').nth(39).wait_for(state='attached')
 t.locator('article').nth(21).locator('button').click()
 assert t.evaluate('!!fav[visible[21]._id]') and t.locator('article').count()==40
 t.locator('#toTop').click()
 t.locator('#toTop').wait_for(state='hidden')
 assert t.evaluate('scrollY===0')
 t.fill('#q','Analis 28682')
 assert t.locator('article').count()==1
 t.evaluate('home();choose(0)')
 assert t.locator('#sizeChoice').input_value()=='0'
 t.select_option('#sizeChoice','20')
 assert not errors, errors
 t.evaluate("""load({source:'SSCASN',data:[{nama_jabatan:'Dosen Lektor',instansi:'Kementerian Pendidikan Tinggi, Sains, dan Teknologi',nama_event:'Seleksi CASN Nasional 2026',event_id:'evt',nama_pendidikan:'S-3 ADMINISTRASI NEGARA',lokasi_formasi:'Universitas Negeri Manado',uraian_tugas:'Tugas akademik '.repeat(100)}]});choose(0);filters={level:'S-3',major:'ADMINISTRASI NEGARA'};render();statusText('Siap',100)""")
 for width in [320,360,390]:
  t.set_viewport_size({'width':width,'height':680})
  assert t.evaluate('document.body.scrollWidth<=innerWidth')
 assert t.locator('#chips button').count()==2
 t.locator('#sync').click()
 assert t.locator('.syncPanel').is_visible()
 t.evaluate('hide()')
 t.locator('#chips button').last.click()
 assert t.evaluate("!filters.major && filters.level==='S-3'")
 t.locator('#chips button').click()
 t.locator('article h3').first.click()
 session=t.context.new_cdp_session(t)
 session.send('Emulation.setTouchEmulationEnabled',{'enabled':True})
 def swipe(y,dy):
  for i in range(11):
   session.send('Input.dispatchTouchEvent',{'type':'touchStart' if i==0 else 'touchMove','touchPoints':[{'x':110,'y':y+i*dy/10}]})
  session.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
  t.wait_for_timeout(300)
 head=t.locator('.detailHead').bounding_box()['y']+22
 swipe(head,35)
 assert t.locator('.detailSheet').is_visible()
 swipe(head+240,-160)
 assert t.evaluate("panelDetail.scrollTop>0")
 swipe(head+145,115)
 assert t.locator('.detailSheet').is_visible()
 t.evaluate('panelDetail.scrollTop=0')
 swipe(head+120,155)
 assert t.locator('#overlay').is_hidden()
 t.locator('article h3').first.click()
 t.evaluate('panelDetail.scrollTop=160')
 swipe(head,145)
 assert t.locator('#overlay').is_hidden()
 assert not errors,errors
