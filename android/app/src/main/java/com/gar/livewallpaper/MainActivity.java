package com.gar.livewallpaper;
import android.app.*;
import android.content.*;
import android.os.Bundle;
import android.webkit.*;

public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        WebView wv = new WebView(this);
        wv.getSettings().setJavaScriptEnabled(true);
        wv.addJavascriptInterface(new Object() {
            @JavascriptInterface
            public void apply(String id, float speed, int fps) {
                getSharedPreferences("cfg", MODE_PRIVATE).edit()
                    .putString("id", id).putFloat("speed", speed).putInt("fps", fps).apply();
                Intent i = new Intent(WallpaperManager.ACTION_CHANGE_LIVE_WALLPAPER);
                i.putExtra(WallpaperManager.EXTRA_LIVE_WALLPAPER_COMPONENT,
                    new ComponentName(MainActivity.this, GarWallpaperService.class));
                startActivity(i);
            }
        }, "AndroidApp");
        wv.loadUrl("file:///android_asset/ui.html");
        setContentView(wv);
    }
}
