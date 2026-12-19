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
    WebView app, portal;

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
            public void onPageFinished(WebView v,String url){
                if("https://local.invalid/index.html".equals(url)){loaded=true;startSync();}
            }
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest req){
                Uri link=req.getUrl();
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
                if(portal==null && req.isForMainFrame() && req.getUrl().toString().equals("https://local.invalid/sync")) startSync();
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
    boolean loaded,foreground;
    @Override protected void onStart(){
        super.onStart();
        foreground=true;
        if(loaded)startSync();
    }
    @Override protected void onStop(){
        foreground=false;
        super.onStop();
    }
    @Override protected void onDestroy(){
        if(portal!=null)dispose(portal);
        root.removeView(app);
        app.destroy();
        super.onDestroy();
    }
    void startSync(){
        if(!loaded||!foreground||portal!=null)return;
        app.evaluateJavascript("beginRefresh()",null);
        WebView current=web();
        portal=current;
        current.setImportantForAccessibility(View.IMPORTANT_FOR_ACCESSIBILITY_NO_HIDE_DESCENDANTS);
        current.setFocusable(false);
        root.addView(current,0,new FrameLayout.LayoutParams(-1,-1));
        current.setWebViewClient(new WebViewClient(){
            boolean started;
            public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){
                return !URL.equals(r.getUrl().toString());
            }
            public void onReceivedError(WebView v,WebResourceRequest r,WebResourceError error){
                if(r.isForMainFrame())fail(v);
            }
            public void onPageFinished(WebView v,String url){
                if(started||v!=portal||!URL.equals(url))return;
                started=true;
                try(InputStream s=getAssets().open("extract.js")){
                    byte[] bytes=new byte[s.available()];
                    new DataInputStream(s).readFully(bytes);
                    v.evaluateJavascript(new String(bytes,"UTF-8"),x->poll(v));
                }catch(Exception e){fail(v);}
            }
        });
        current.loadUrl(URL);
        app.postDelayed(()->fail(current),180000);
    }
    void dispose(WebView v){
        portal=null;
        root.removeView(v);
        v.stopLoading();
        v.destroy();
    }
    void fail(WebView v){
        if(v!=portal)return;
        dispose(v);
        app.evaluateJavascript("refreshFailed()",null);
    }
    void poll(WebView v){
        if(v!=portal)return;
        v.evaluateJavascript("[window.syncState,window.eventCount||0,(window.catalogParts||[]).length,window.syncState==='ready'?window.catalogParts.reduce((n,s)=>n+s.length,0):0]",x->{
            if(v!=portal)return;
            try{
                JSONArray state=new JSONArray(x);
                String stage=state.optString(0);
                int count=state.getInt(1),done=state.getInt(2),size=state.getInt(3);
                if("failed".equals(stage)){fail(v);return;}
                app.evaluateJavascript("syncProgress("+done+","+count+",0,"+size+")",null);
                if("ready".equals(stage)&&size>0&&done==count)transfer(v,0,count,0,0,size);
                else app.postDelayed(()->poll(v),450);
            }catch(Exception e){fail(v);}
        });
    }
    void transfer(WebView v,int index,int count,int pos,int received,int size){
        if(v!=portal)return;
        int end=pos+160000;
        v.evaluateJavascript("window.catalogParts["+index+"].slice("+pos+","+end+")",x->{
            if(v!=portal)return;
            try{
                Object value=new JSONTokener(x).nextValue();
                if(!(value instanceof String))throw new IOException();
                String part=(String)value;
                boolean last=part.length()<end-pos;
                String safe=JSONObject.quote(part).replace("\u2028","\\u2028").replace("\u2029","\\u2029");
                int progress=received+part.length();
                app.evaluateJavascript("syncProgress(0,0,"+progress+","+size+");acceptChunk("+safe+","+last+")",ok->{
                    if(v!=portal)return;
                    if(!"true".equals(ok)){fail(v);return;}
                    if(!last)transfer(v,index,count,end,progress,size);
                    else if(index+1<count)transfer(v,index+1,count,0,progress,size);
                    else{dispose(v);app.evaluateJavascript("finishRefresh()",null);}
                });
            }catch(Exception e){fail(v);}
        });
    }
    public void onBackPressed(){
        app.evaluateJavascript("back()",x->{if(!"true".equals(x))moveTaskToBack(true);});
    }
}
