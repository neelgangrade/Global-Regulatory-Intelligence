package app.regintel;
import android.app.Activity;import android.content.Intent;import android.net.Uri;import android.os.Bundle;import android.webkit.*;
public class MainActivity extends Activity{
static final String HOME="__URL__";WebView w;
@Override protected void onCreate(Bundle b){super.onCreate(b);w=new WebView(this);setContentView(w);
w.getSettings().setJavaScriptEnabled(true);w.getSettings().setDomStorageEnabled(true);
w.setWebViewClient(new WebViewClient(){@Override public boolean shouldOverrideUrlLoading(WebView v,String u){if(u.startsWith(HOME))return false;try{startActivity(new Intent(Intent.ACTION_VIEW,Uri.parse(u)));}catch(Exception e){}return true;}});
w.loadUrl(HOME);}
@Override public void onBackPressed(){if(w.canGoBack())w.goBack();else super.onBackPressed();}}
