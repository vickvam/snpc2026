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
 t.evaluate("""load({source:'Simulasi',data:['S-3','D-IV','D-III','S-1','SMA','D-I','D-II','S-2'].map((d,i)=>({nama_jabatan:'Analis '+i,instansi:'Badan Pusat Statistik',nama_event:'Uji',jumlah:5,nama_pendidikan:d+' Contoh',usia_min:18,usia_max:35,penghasilan_min:i===1?'Rp3.000.000':i===2?4000000:null,penghasilan_max:i===1?'7.500.000':i===2?8500000:null,persyaratan:[{nama:'Ijazah',mandatory:1},{nama:'Sertifikat',mandatory:0},{nama:'Lampiran',wajib_label:'Tidak wajib'}]}))});choose(0)""")
 assert t.evaluate("values('level')")==['SMA','D-I','D-II','D-III','D-IV','S-1','S-2','S-3']
 for mode,expected in [('Gaji tertinggi','Analis 2'),('Gaji terendah','Analis 1')]:
  t.get_by_text('Filter',exact=True).click()
  t.locator('#sort').click()
  t.locator('#choices').get_by_text(mode,exact=True).click()
  t.get_by_text('Terapkan',exact=True).click()
  assert t.locator('article h3').first.inner_text()==expected
  assert t.locator('article .pay').last.inner_text().endswith('Belum tercantum')
 t.locator('article').first.click()
 assert t.locator('.sheet .must').inner_text()=='Wajib'
 assert t.locator('.sheet .optional').count()==2
 assert 'Rp3.000.000 – Rp7.500.000' in t.locator('.sheet .pay').inner_text()
 assert '18 – 35 tahun' in t.locator('.sheet .age').inner_text()
 assert t.evaluate("document.querySelector('.sheet').scrollWidth<=innerWidth")
 assert not errors,errors
