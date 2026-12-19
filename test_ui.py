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
 t.get_by_text('Coba dengan',exact=False).click()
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
 t.evaluate(Path('assets/extract.js').read_text())
 t.wait_for_function('window.__lacak.length>0')
 t.evaluate('window.buffer=window.__lacak;receive()')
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
 assert t.locator('article .external').count()==2
 assert t.evaluate("portalLink(visible[0])").endswith('#:~:text=Jabatan%200,Kota%200')
 assert t.evaluate("portalLink({link_formasi:'/daftar-formasi/test'})")=='https://sscasn.bkn.go.id/daftar-formasi/test'
 assert t.evaluate("officialLink({url:'https://fakebkn.go.id/test'})")==''
 t.locator('article h3').first.click()
 assert t.locator('.sheet .external').count()==1
 assert not errors,errors
 t.evaluate("""hide();load({source:'Simulasi',data:Array.from({length:21},(_,i)=>({nama_jabatan:'Analis',instansi:'Badan Intelijen Negara',nama_event:'CASN Nasional 2026',event_id:'evt',jenis_formasi:'Umum',lokasi_formasi:'Unit '+i}))});choose(0)""")
 assert t.evaluate("getComputedStyle(document.querySelector('.moreResults')).backgroundColor!==getComputedStyle(document.querySelector('.external')).backgroundColor")
 t.locator('.moreResults').click()
 assert t.locator('article').count()==21
 target=t.evaluate("JSON.parse(new URL(lookupLink(visible[2])).searchParams.get('data'))")
 lookup=Path('assets/lookup.js').read_text()
 for ambiguous in [False,True]:
  second='Unit 2' if ambiguous else 'Unit 1'
  t.set_content("""<button data-tabid="evt" aria-pressed="true">CASN Nasional 2026</button>
   <button data-tabid="Badan Intelijen Negara" onclick="this.setAttribute('aria-pressed','true')">Badan Intelijen Negara</button>
   <div><div><input id="filter-nama-jabatan"></div><ul><li>Analis</li></ul></div>
   <div><div><input id="filter-lokasi-formasi"></div><ul><li>Unit 2</li></ul></div>
   <div><div><input id="filter-jenis-formasi"></div><ul><li>Umum</li></ul></div>
   <button onclick="document.body.dataset.searched='yes'">CARI</button>
   <button onclick="document.body.dataset.opened='first'"><h3>Analis</h3><p>Badan Intelijen Negara</p><span>CASN Nasional 2026</span><span>Umum</span><span>"""+second+"""</span></button>
   <button onclick="document.body.dataset.opened='second'"><h3>Analis</h3><p>Badan Intelijen Negara</p><span>CASN Nasional 2026</span><span>Umum</span><span>Unit 2</span></button>""")
  t.evaluate(lookup,target)
  assert t.evaluate("document.body.dataset.searched")=='yes'
  assert t.evaluate("document.body.dataset.opened")== (None if ambiguous else 'second')
  assert t.evaluate("window.lookupStatus")==('manual' if ambiguous else 'opened')
 assert not errors,errors
 t.goto(Path('assets/index.html').resolve().as_uri())
 t.wait_for_timeout(200)
 t.evaluate("""load({source:'Simulasi',data:[{nama_jabatan:'PENELAAH TEKNIS INTELIJEN',instansi:'Badan Intelijen Negara',nama_event:'Seleksi CASN Nasional 2026',jenis_pengadaan:'CPNS',jenis_formasi:'UMUM',jumlah:2,usia_min:18,usia_max:35,penghasilan_min:4500000,penghasilan_max:6500000,lokasi_formasi:'PENELAAH TEKNIS INTELIJEN PADA DEPUTI BIDANG KONTRA INTELIJEN',nama_pendidikan:'S-1 KEBIJAKAN PUBLIK | S-1 POLITIK | S-1 HUKUM INTERNASIONAL | S-1 PSIKOLOGI'}]});choose(0)""")
 for width in [320,375,420]:
  t.set_viewport_size({'width':width,'height':820})
  assert 'CASN 2026 Tracker' in t.inner_text('header')
  assert 'Aplikasi independen' not in t.inner_text('main')
  t.locator('article .external').click()
  assert 'KONTRA INTELIJEN' in t.inner_text('.vacancy')
  assert 'Rp 4.500.000' in t.inner_text('.facts')
  assert t.evaluate("document.querySelector('.sheet').scrollWidth<=innerWidth && document.body.scrollWidth<=innerWidth")
  t.locator('.topbar button').first.click()
 assert not errors,errors
 t.evaluate("load({source:'SSCASN',data:rows});choose(0)")
 t.locator('article .external').click()
 assert t.locator('.register').is_visible()
 t.evaluate('lookupFallback()')
 assert 'Pilih manual' in t.inner_text('#lookupState')
 assert 'KONTRA INTELIJEN' in t.inner_text('.vacancy')
 assert not errors,errors
