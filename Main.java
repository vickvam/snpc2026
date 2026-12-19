package id.vickvam.snpc;

import android.app.*;
import android.os.Bundle;
import android.view.*;
import android.webkit.*;
import android.widget.*;
import android.content.Intent;
import android.net.Uri;
import java.io.*;
import org.json.*;

public class Main extends Activity {
    static final String URL="https://sscasn.bkn.go.id/daftar-formasi/";
    FrameLayout root;
    LinearLayout panel;
    boolean preview;
    WebView app, portal;
    ValueCallback<Uri[]> upload;
    boolean busy;
    public void onCreate(Bundle b){
        super.onCreate(b);
        root=new FrameLayout(this);
        root.setBackgroundColor(0xff103f40);
        if(android.os.Build.VERSION.SDK_INT>=35)
            root.setOnApplyWindowInsetsListener((v,w)->{
                android.graphics.Insets i=w.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout()|WindowInsets.Type.ime());
                v.setPadding(i.left,i.top,i.right,i.bottom);return w;
            });
        setContentView(root);
        app=web();
        root.addView(app,-1,-1);
        app.setWebViewClient(new WebViewClient(){
            public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){
                try{if(r.getUrl().toString().equals("https://local.invalid/agencies.webp")) return new WebResourceResponse("image/webp",null,getAssets().open("agencies.webp"));}catch(Exception ignored){}
                try{if(r.getUrl().toString().equals("https://local.invalid/index.html")) return new WebResourceResponse("text/html","UTF-8",getAssets().open("index.html"));}catch(Exception ignored){}
                return new WebResourceResponse("text/plain","UTF-8",null);
            }
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest req){
                Uri link=req.getUrl();
                if(req.isForMainFrame() && portal==null && link.toString().startsWith("https://local.invalid/lookup?data=")){
                    try{open(new JSONObject(link.getQueryParameter("data")));}catch(Exception ignored){}
                    return true;
                }
                if(link.toString().equals("https://local.invalid/cancel")){
                    if(preview&&portal!=null)close();
                    return true;
                }
                if(link.toString().equals("https://local.invalid/manual")){
                    if(preview&&portal!=null)reveal();
                    return true;
                }
                String host=link.getHost();
                if(req.isForMainFrame() && req.hasGesture() && "https".equals(link.getScheme())
                    && host!=null && (host.equals("bkn.go.id")||host.endsWith(".bkn.go.id"))
                    && link.getUserInfo()==null && link.getPort()==-1){
                    try{
                        startActivity(new Intent(Intent.ACTION_VIEW,link).addCategory(Intent.CATEGORY_BROWSABLE));
                    }catch(android.content.ActivityNotFoundException e){
                        Toast.makeText(Main.this,"Browser tidak ditemukan",Toast.LENGTH_LONG).show();
                    }
                    return true;
                }
                if(portal==null && req.isForMainFrame() && req.getUrl().toString().equals("https://local.invalid/sync")) open(null);
                return true;
            }
        });
        app.setWebChromeClient(new WebChromeClient(){
            public boolean onShowFileChooser(WebView v,ValueCallback<Uri[]> cb,FileChooserParams params){
                upload=cb;
                Intent i=new Intent(Intent.ACTION_OPEN_DOCUMENT).setType("*/*").addCategory(Intent.CATEGORY_OPENABLE);
                try{startActivityForResult(i,12);}catch(Exception e){cb.onReceiveValue(null);upload=null;}
                return true;
            }
        });
        app.loadUrl("https://local.invalid/index.html");
    }
    WebView web(){
        WebView v=new WebView(this);
        v.getSettings().setJavaScriptEnabled(true);
        v.getSettings().setDomStorageEnabled(true);
        v.getSettings().setAllowFileAccess(false);
        v.getSettings().setAllowContentAccess(false);
        return v;
    }
    public void onActivityResult(int request,int result,Intent data){
        super.onActivityResult(request,result,data);
        if(upload!=null){
            Uri u=result==RESULT_OK && data!=null?data.getData():null;
            upload.onReceiveValue(u!=null && "content".equals(u.getScheme())?new Uri[]{u}:null);
            upload=null;
        }
    }
    void open(JSONObject target){
        preview=target!=null;
        if(!preview)app.setVisibility(View.GONE);
        panel=new LinearLayout(this);panel.setOrientation(1);
        root.addView(panel,-1,-1);
        if(preview){app.bringToFront();panel.setDescendantFocusability(ViewGroup.FOCUS_BLOCK_DESCENDANTS);}
        LinearLayout bar=new LinearLayout(this);
        panel.addView(bar,-1,-2);
        String[] labels={"Tutup","Muat ulang",target==null?"Ambil data":"Browser"};
        for(int j=0;j<3;j++){
            int n=j;
            Button t=new Button(this);t.setText(labels[j]);t.setAllCaps(false);t.setTextSize(13);
            bar.addView(t,new LinearLayout.LayoutParams(0,-2,1));
            t.setOnClickListener(x->{if(!busy){if(n==0)close();else if(n==1)portal.reload();else if(target==null)read();else{
                try{startActivity(new Intent(Intent.ACTION_VIEW,Uri.parse(URL)));}
                catch(android.content.ActivityNotFoundException e){Toast.makeText(this,"Browser tidak ditemukan",Toast.LENGTH_SHORT).show();}
            }}});
        }
        TextView hint=new TextView(this);hint.setTextColor(0xffffffff);hint.setPadding(24,10,24,20);
        hint.setText("Pilih seleksi di SSCASN. Setelah hasil muncul, tekan Ambil data untuk menyalin seleksi yang sudah dimuat.");
        String title=target==null?"":target.optString("instansi")+" · "+target.optString("nama_jabatan");
        if(target!=null){hint.setMaxLines(3);hint.setText("Mencari "+title);}
        panel.addView(hint);
        portal=web();
        portal.setWebViewClient(new WebViewClient(){
            public void onPageFinished(WebView v,String url){
                if(target==null||portal!=v||!url.startsWith(URL))return;
                try(InputStream in=getAssets().open("lookup.js")){
                    byte[] code=new byte[in.available()];new DataInputStream(in).readFully(code);
                    String script=new String(code,"UTF-8").trim();
                    String param=android.util.Base64.encodeToString(target.toString().getBytes("UTF-8"),android.util.Base64.NO_WRAP);
                    hint.setText("Mencari "+title);
                    v.evaluateJavascript("if(!window.lookupStatus){"+script+"(JSON.parse(new TextDecoder().decode(Uint8Array.from(atob('"+param+"'),x=>x.charCodeAt(0)))));}",x->status(v,hint,title,0));
                }catch(Exception ex){hint.setText("Pilih manual: "+title);}
            }
            public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){
                if(r.hasGesture()&&"https://daftar-sscasn.bkn.go.id/login".equals(r.getUrl().toString())){
                    try{startActivity(new Intent(Intent.ACTION_VIEW,r.getUrl()));}
                    catch(android.content.ActivityNotFoundException e){Toast.makeText(Main.this,"Browser tidak ditemukan",Toast.LENGTH_SHORT).show();}
                    return true;
                }
                return !r.getUrl().toString().startsWith(URL);
            }
        });
        panel.addView(portal,-1,-1);
        if(preview){
            WebView current=portal;
            app.postDelayed(()->{if(portal==current&&preview)app.evaluateJavascript("lookupFallback()",null);},25000);
        }
        portal.loadUrl(URL);
    }
    void reveal(){
        preview=false;
        panel.setDescendantFocusability(ViewGroup.FOCUS_AFTER_DESCENDANTS);
        app.setVisibility(View.GONE);
        panel.bringToFront();
    }
    void status(WebView v,TextView hint,String title,int n){
        if(v!=portal)return;
        v.evaluateJavascript("window.lookupStatus",value->{
            if(v!=portal)return;
            if("\"opened\"".equals(value)){hint.setText("Detail SSCASN · "+title);if(preview)reveal();}
            else if("\"manual\"".equals(value)||n>=110){
                hint.setText(title);
                if(preview)app.evaluateJavascript("lookupFallback()",null);
            }
            else v.postDelayed(()->status(v,hint,title,n+1),500);
        });
    }
    void close(){
        preview=false;
        root.removeView(panel);panel.removeView(portal);portal.destroy();portal=null;
        app.setVisibility(View.VISIBLE);
    }
    void read(){
        if(portal.getUrl()==null||!portal.getUrl().startsWith(URL))return;
        busy=true;
        Toast.makeText(this,"Membaca formasi…",Toast.LENGTH_SHORT).show();
        try(InputStream s=getAssets().open("extract.js")){
            byte[] a=new byte[s.available()]; new DataInputStream(s).readFully(a);
            portal.evaluateJavascript(new String(a,"UTF-8"),x->poll(0));
        }catch(Exception e){fail();}
    }
    void fail(){
        busy=false;
        Toast.makeText(this,"Belum bisa membaca data. Tunggu hasil SSCASN atau gunakan impor JSON.",Toast.LENGTH_LONG).show();
    }
    void poll(int n){
        portal.evaluateJavascript("window.__lacak?.length || 0",x->{
            try{
                int len=Integer.parseInt(x);
                if(len>0)copy(0,len);
                else if(n<80)portal.postDelayed(()->poll(n+1),250);
                else fail();
            }catch(Exception e){fail();}
        });
    }
    void copy(int pos,int len){
        int end=Math.min(len,pos+180000);
        portal.evaluateJavascript("window.__lacak.slice("+pos+","+end+")",x->{
            try{
                Object str=new JSONTokener(x).nextValue();
                if(!(str instanceof String))throw new IOException();
                String safe=JSONObject.quote((String)str).replace("\u2028","\\u2028").replace("\u2029","\\u2029");
                app.evaluateJavascript("window.buffer="+(pos==0?"":"window.buffer+")+safe+";void 0",y->{
                    if(end<len)copy(end,len);
                    else{busy=false;close();app.evaluateJavascript("receive()",null);}
                });
            }catch(Exception e){fail();}
        });
    }
    public void onBackPressed(){
        if(portal!=null&&!preview){if(!busy)close();return;}
        app.evaluateJavascript("back()",x->{if(!"true".equals(x))moveTaskToBack(true);});
    }
}
