package com.garnold.garlivewallpaper;

import android.app.Activity;
import android.app.WallpaperManager;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.graphics.Canvas;
import android.graphics.Color;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.service.wallpaper.WallpaperService;
import android.view.Gravity;
import android.view.SurfaceHolder;
import android.view.View;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.widget.AdapterView;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.Spinner;
import android.widget.TextView;

public class GarApp {

    // 1. GIAO DIỆN HTML/CANVAS TÍCH HỢP SẴN (KHÔNG CẦN TỆP RỜI)
    public static String getWallpaperHtml(int mode) {
        return "<!doctype html><html><body style='margin:0;background:#090d16;overflow:hidden;'>"
            + "<canvas id='c'></canvas><script>"
            + "const c=document.getElementById('c'),x=c.getContext('2d');"
            + "let w=c.width=innerWidth,h=c.height=innerHeight,mode=" + mode + ";"
            + "window.onresize=()=>{w=c.width=innerWidth;h=c.height=innerHeight;};"
            + "let p=Array.from({length:70},()=>({x:Math.random()*w,y:Math.random()*h,r:Math.random()*2+1,v:Math.random()*1.5+0.4}));"
            + "let cols=Math.floor(w/16),drops=Array(cols).fill(1),t=0;"
            + "function draw(){"
            + "  if(mode===0){" // Vũ trụ
            + "    x.fillStyle='rgba(9,13,22,0.25)';x.fillRect(0,0,w,h);x.fillStyle='#60a5fa';"
            + "    p.forEach(s=>{s.y-=s.v;if(s.y<0)s.y=h;x.beginPath();x.arc(s.x,s.y,s.r,0,Math.PI*2);x.fill();});"
            + "  }else if(mode===1){" // Matrix
            + "    x.fillStyle='rgba(0,0,0,0.08)';x.fillRect(0,0,w,h);x.fillStyle='#22c55e';x.font='15px monospace';"
            + "    drops.forEach((y,i)=>{x.fillText(Math.random()>0.5?'1':'0',i*16,y*16);if(y*16>h&&Math.random()>0.975)drops[i]=0;drops[i]++;});"
            + "  }else{" // Sóng biển Aurora
            + "    x.fillStyle='#090d16';x.fillRect(0,0,w,h);t+=0.03;"
            + "    for(let k=0;k<3;k++){x.beginPath();x.strokeStyle=k===0?'#3b82f6':(k===1?'#06b6d4':'#8b5cf6');x.lineWidth=2;"
            + "    for(let i=0;i<w;i+=10){let y=h/2+Math.sin(i*0.01+t+k)*60;i===0?x.moveTo(i,y):x.lineTo(i,y);}x.stroke();}"
            + "  }"
            + "  requestAnimationFrame(draw);"
            + "}draw();</script></body></html>";
    }

    // 2. CÔNG CỤ ĐIỀU KHIỂN (MÀN HÌNH CHÍNH KHI MỞ APP)
    public static class ControlActivity extends Activity {
        @Override
        protected void onCreate(Bundle savedInstanceState) {
            super.onCreate(savedInstanceState);
            SharedPreferences prefs = getSharedPreferences("gar_cfg", MODE_PRIVATE);

            LinearLayout root = new LinearLayout(this);
            root.setOrientation(LinearLayout.VERTICAL);
            root.setBackgroundColor(Color.parseColor("#111318"));
            root.setPadding(60, 100, 60, 60);
            root.setGravity(Gravity.CENTER_HORIZONTAL);

            TextView title = new TextView(this);
            title.setText("Gar Live Wallpaper");
            title.setTextColor(Color.WHITE);
            title.setTextSize(26);
            title.setPadding(0, 0, 0, 40);
            root.addView(title);

            // Chọn hiệu ứng
            TextView lblMode = new TextView(this);
            lblMode.setText("Chọn hiệu ứng nền:");
            lblMode.setTextColor(Color.LTGRAY);
            root.addView(lblMode);

            Spinner spMode = new Spinner(this);
            String[] modes = {"1. Vũ trụ (Space)", "2. Ma trận (Matrix)", "3. Sóng cực quang (Waves)"};
            ArrayAdapter<String> adMode = new ArrayAdapter<>(this, android.R.layout.simple_spinner_dropdown_item, modes);
            spMode.setAdapter(adMode);
            spMode.setSelection(prefs.getInt("mode", 0));
            spMode.setOnItemSelectedListener(new AdapterView.OnItemSelectedListener() {
                public void onItemSelected(AdapterView<?> p, View v, int pos, long id) {
                    prefs.edit().putInt("mode", pos).apply();
                }
                public void onNothingSelected(AdapterView<?> p) {}
            });
            root.addView(spMode);

            // Chọn FPS tiết kiệm pin
            TextView lblFps = new TextView(this);
            lblFps.setText("\nGiới hạn FPS (Tiết kiệm pin):");
            lblFps.setTextColor(Color.LTGRAY);
            root.addView(lblFps);

            Spinner spFps = new Spinner(this);
            String[] fpsList = {"15 FPS (Siêu tiết kiệm pin)", "30 FPS (Cân bằng mượt)", "60 FPS (Tối đa)"};
            int[] fpsValues = {66, 33, 16};
            ArrayAdapter<String> adFps = new ArrayAdapter<>(this, android.R.layout.simple_spinner_dropdown_item, fpsList);
            spFps.setAdapter(adFps);
            spFps.setSelection(prefs.getInt("fps_idx", 1));
            spFps.setOnItemSelectedListener(new AdapterView.OnItemSelectedListener() {
                public void onItemSelected(AdapterView<?> p, View v, int pos, long id) {
                    prefs.edit().putInt("fps_idx", pos).putInt("delay", fpsValues[pos]).apply();
                }
                public void onNothingSelected(AdapterView<?> p) {}
            });
            root.addView(spFps);

            // Nút áp dụng hình nền động
            Button btnApply = new Button(this);
            btnApply.setText("ÁP DỤNG HÌNH NỀN ĐỘNG");
            btnApply.setBackgroundColor(Color.parseColor("#2563eb"));
            btnApply.setTextColor(Color.WHITE);
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            lp.setMargins(0, 60, 0, 0);
            btnApply.setLayoutParams(lp);
            btnApply.setOnClickListener(v -> {
                Intent intent = new Intent(WallpaperManager.ACTION_CHANGE_LIVE_WALLPAPER);
                intent.putExtra(WallpaperManager.EXTRA_LIVE_WALLPAPER_COMPONENT,
                    new ComponentName(this, EngineService.class));
                startActivity(intent);
            });
            root.addView(btnApply);

            setContentView(root);
        }
    }

    // 3. TRÁI TIM CHẠY NGẦM HÌNH NỀN ĐỘNG (TỰ DỪNG 0% CPU/GPU KHI ẨN)
    public static class EngineService extends WallpaperService {
        @Override
        public Engine onCreateEngine() {
            return new GarEngine();
        }

        private class GarEngine extends Engine {
            private WebView webView;
            private final Handler handler = new Handler(Looper.getMainLooper());
            private boolean visible = true;
            private int currentMode = -1;

            private final Runnable loop = new Runnable() {
                @Override
                public void run() {
                    SharedPreferences prefs = getSharedPreferences("gar_cfg", Context.MODE_PRIVATE);
                    int mode = prefs.getInt("mode", 0);
                    int delay = prefs.getInt("delay", 33);

                    if (mode != currentMode && webView != null) {
                        currentMode = mode;
                        webView.loadDataWithBaseURL(null, getWallpaperHtml(mode), "text/html", "UTF-8", null);
                    }

                    SurfaceHolder holder = getSurfaceHolder();
                    Canvas canvas = null;
                    try {
                        canvas = holder.lockCanvas();
                        if (canvas != null && webView != null) {
                            webView.layout(0, 0, canvas.getWidth(), canvas.getHeight());
                            webView.draw(canvas);
                        }
                    } finally {
                        if (canvas != null) holder.unlockCanvasAndPost(canvas);
                    }

                    if (visible) handler.postDelayed(this, delay);
                }
            };

            @Override
            public void onCreate(SurfaceHolder surfaceHolder) {
                super.onCreate(surfaceHolder);
                webView = new WebView(EngineService.this);
                WebSettings s = webView.getSettings();
                s.setJavaScriptEnabled(true);
            }

            @Override
            public void onVisibilityChanged(boolean visible) {
                this.visible = visible;
                handler.removeCallbacks(loop);
                if (visible) {
                    if (webView != null) webView.onResume();
                    handler.post(loop);
                } else {
                    if (webView != null) webView.onPause(); // Dừng hoàn toàn khi mở app khác/tắt màn hình
                }
            }

            @Override
            public void onSurfaceDestroyed(SurfaceHolder holder) {
                super.onSurfaceDestroyed(holder);
                visible = false;
                handler.removeCallbacks(loop);
                if (webView != null) webView.destroy();
            }
        }
    }
}
