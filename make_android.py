import os

os.makedirs("app/src/main/java/com/gar/livewallpaper", exist_ok=True)
os.makedirs("app/src/main/res/xml", exist_ok=True)
os.makedirs("app/src/main/assets", exist_ok=True)

open("settings.gradle", "w").write('rootProject.name = "GarLiveWallpaper"\ninclude ":app"\n')
open("build.gradle", "w").write('buildscript { repositories { google(); mavenCentral() }; dependencies { classpath "com.android.tools.build:gradle:8.2.2" } }\nallprojects { repositories { google(); mavenCentral() } }\n')
open("app/build.gradle", "w").write('plugins { id "com.android.application" }\nandroid { namespace "com.gar.livewallpaper"; compileSdk 34; defaultConfig { applicationId "com.gar.livewallpaper"; minSdk 24; targetSdk 34; versionCode 2; versionName "2.0.0" }; compileOptions { sourceCompatibility JavaVersion.VERSION_17; targetCompatibility JavaVersion.VERSION_17 } }\n')

manifest = '\x3cmanifest xmlns:android="http://android.com">\x3cuses-feature android:name="android.software.live_wallpaper" android:required="true" />\x3capplication android:label="Gar Live Wallpaper" android:theme="@android:style/Theme.DeviceDefault.NoActionBar">\x3cactivity android:name=".MainActivity" android:exported="true">\x3cintent-filter>\x3caction android:name="android.intent.action.MAIN" />\x3ccategory android:name="android.intent.category.LAUNCHER" />\x3c/intent-filter>\x3c/activity>\x3cservice android:name=".GarWallpaperService" android:exported="true" android:label="Gar Live Wallpaper" android:permission="android.permission.BIND_WALLPAPER">\x3cintent-filter>\x3caction android:name="android.service.wallpaper.WallpaperService" />\x3c/intent-filter>\x3cmeta-data android:name="android.service.wallpaper" android:resource="@xml/wallpaper" />\x3c/service>\x3c/application>\x3c/manifest>'
open("app/src/main/AndroidManifest.xml", "w").write(manifest)
open("app/src/main/res/xml/wallpaper.xml", "w").write('\x3cwallpaper xmlns:android="http://android.com" />')

java_main = """package com.gar.livewallpaper;
import android.app.*; import android.content.*; import android.os.Bundle; import android.webkit.*;
public class MainActivity extends Activity {
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        WebView w = new WebView(this);
        w.getSettings().setJavaScriptEnabled(true);
        w.addJavascriptInterface(new Object() {
            @JavascriptInterface
            public void apply(String id, float sp, int fps) {
                getSharedPreferences("cfg", MODE_PRIVATE).edit().putString("id", id).putFloat("sp", sp).putInt("fps", fps).apply();
                Intent i = new Intent(WallpaperManager.ACTION_CHANGE_LIVE_WALLPAPER);
                i.putExtra(WallpaperManager.EXTRA_LIVE_WALLPAPER_COMPONENT, new ComponentName(MainActivity.this, GarWallpaperService.class));
                startActivity(i);
            }
        }, "App");
        w.loadUrl("file:///android_asset/ui.html");
        setContentView(w);
    }
}"""
open("app/src/main/java/com/gar/livewallpaper/MainActivity.java", "w").write(java_main)

java_svc = """package com.gar.livewallpaper;
import android.content.SharedPreferences; import android.graphics.*; import android.os.*; import android.service.wallpaper.WallpaperService; import android.view.SurfaceHolder; import android.webkit.*;
public class GarWallpaperService extends WallpaperService {
    public Engine onCreateEngine() { return new WebEngine(); }
    class WebEngine extends Engine {
        WebView wv; Handler h = new Handler(Looper.getMainLooper()); boolean vis = false;
        Runnable draw = new Runnable() {
            public void run() {
                if (!vis || wv == null) return;
                SurfaceHolder sh = getSurfaceHolder(); Canvas c = null;
                try { c = sh.lockCanvas(); if (c != null) wv.draw(c); } finally { if (c != null) sh.unlockCanvasAndPost(c); }
                SharedPreferences p = getSharedPreferences("cfg", MODE_PRIVATE);
                h.postDelayed(this, 1000 / Math.max(15, p.getInt("fps", 30)));
            }
        };
        public void onCreate(SurfaceHolder sh) { super.onCreate(sh); wv = new WebView(getApplicationContext()); wv.getSettings().setJavaScriptEnabled(true); }
        public void onSurfaceChanged(SurfaceHolder sh, int f, int w, int ht) {
            super.onSurfaceChanged(sh, f, w, ht);
            wv.measure(android.view.View.MeasureSpec.makeMeasureSpec(w, android.view.View.MeasureSpec.EXACTLY), android.view.View.MeasureSpec.makeMeasureSpec(ht, android.view.View.MeasureSpec.EXACTLY));
            wv.layout(0, 0, w, ht);
            SharedPreferences p = getSharedPreferences("cfg", MODE_PRIVATE);
            wv.loadUrl("file:///android_asset/wall.html?id=" + p.getString("id", "space") + "&sp=" + p.getFloat("sp", 1f) + "&fps=" + p.getInt("fps", 30));
        }
        public void onVisibilityChanged(boolean v) { vis = v; h.removeCallbacks(draw); if (v) h.post(draw); }
        public void onDestroy() { super.onDestroy(); h.removeCallbacks(draw); if (wv != null) wv.destroy(); }
    }
}"""
open("app/src/main/java/com/gar/livewallpaper/GarWallpaperService.java", "w").write(java_svc)

lib_js = r"""const R=(a=1)=>Math.random()*a, TAU=Math.PI*2;
const pts=(s,n,f)=>s.p||(s.p=Array.from({length:n},f));
const bg=(c,w,h,col,x=0,y=0)=>{c.fillStyle=col;c.fillRect(x,y,w,h)};
const dot=(c,x,y,r,col)=>{c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,TAU);c.fill()};
const LIB={
space:['Bay trong vũ trụ',(c,w,h,t,d,s)=>{bg(c,w,h,'#02030a');for(const p of pts(s,400,()=>({x:R(2)-1,y:R(2)-1,z:R(1)+.02}))){p.z-=d*.15;if(p.z<.02)p.z=1;dot(c,w/2+p.x/p.z*w/2,h/2+p.y/p.z*h/2,(1-p.z)*w/300+.5,'#fff')}}],
matrix:['Mưa Matrix',(c,w,h,t,d,s)=>{const f=Math.max(12,w/35);bg(c,w,h,'rgba(0,0,0,.09)');c.font=f+'px monospace';c.fillStyle='#3f6';pts(s,Math.ceil(w/f),()=>({y:R(60)})).forEach((p,i)=>{p.y+=d*18;c.fillText(String.fromCharCode(0x30A0+R(96)|0),i*f,p.y*f);if(p.y*f>h&&R()<.05)p.y=0})}],
waves:['Sóng biển',(c,w,h,t)=>{bg(c,w,h,'#06182f');for(let i=0;i<5;i++){c.fillStyle=`hsla(${190+i*8},80%,${25+i*8}%,.6)`;c.beginPath();c.moveTo(0,h);for(let x=0;x<=w+20;x+=20)c.lineTo(x,h*(.5+i*.09)+Math.sin(x/w*6+t*(1+i*.3)+i)*h*.04);c.lineTo(w,h);c.fill()}}],
aurora:['Cực quang',(c,w,h,t)=>{bg(c,w,h,'#030b14');c.globalCompositeOperation='lighter';for(let i=0;i<6;i++){const x=w*(.5+.45*Math.sin(t*.2+i*1.7)),y=h*(.4+.2*Math.cos(t*.3+i)),g=c.createRadialGradient(x,y,0,x,y,h*.5);g.addColorStop(0,`hsla(${120+i*35},90%,55%,.25)`);g.addColorStop(1,'transparent');bg(c,w,h,g)}c.globalCompositeOperation='source-over'}],
snow:['Tuyết rơi',(c,w,h,t,d,s)=>{bg(c,w,h,'#14233d');for(const p of pts(s,200,()=>({x:R(),y:R(),r:R(3)+1}))){p.y=(p.y+d*p.r*.03)%1;dot(c,p.x*w+Math.sin(t+p.r*9)*10,p.y*h,p.r*w/500,'#fff')}}],
rain:['Mưa đêm',(c,w,h,t,d,s)=>{bg(c,w,h,'#0b1018');c.strokeStyle='rgba(150,190,255,.5)';c.beginPath();for(const p of pts(s,250,()=>({x:R(),y:R(),v:R(.5)+.8}))){p.y=(p.y+d*p.v)%1;c.moveTo(p.x*w,p.y*h);c.lineTo(p.x*w-w*.01,p.y*h+h*.03*p.v)}c.stroke()}],
firefly:['Đom đóm',(c,w,h,t,d,s)=>{bg(c,w,h,'#07130c');for(const p of pts(s,50,()=>({x:R(),y:R(),a:R(TAU)}))){const x=(p.x+Math.sin(t*.2+p.a)*.05)*w,y=(p.y+Math.cos(t*.3+p.a*2)*.05)*h,o=.5+.5*Math.sin(t*2+p.a*5);dot(c,x,y,w/50,`rgba(220,255,80,${o*.15})`);dot(c,x,y,w/180,`rgba(240,255,150,${o})`)}}],
synth:['Synthwave',(c,w,h,t)=>{bg(c,w,h,'#140326');const m=h*.6;dot(c,w/2,m,w*.3,'#ff4fa0');bg(c,w,h-m,'#0a0118',0,m);c.strokeStyle='#0ff';c.beginPath();for(let i=0;i<14;i++){const k=((i+t)%14)/14,y=m+k*k*(h-m);c.moveTo(0,y);c.lineTo(w,y)}for(let i=-10;i<=10;i++){c.moveTo(w/2+i*w/30,m);c.lineTo(w/2+i*w/4,h)}c.stroke()}],
net:['Mạng lưới hạt',(c,w,h,t,d,s)=>{bg(c,w,h,'#0d1117');const a=pts(s,60,()=>({x:R(),y:R(),u:R(.04)-.02,v:R(.04)-.02}));a.forEach((p,i)=>{p.x=(p.x+p.u*d+1)%1;p.y=(p.y+p.v*d+1)%1;dot(c,p.x*w,p.y*h,w/200,'#7cf');for(let j=i+1;j<a.length;j++){const q=a[j],l=Math.hypot((p.x-q.x)*w,(p.y-q.y)*h)/(w*.25);if(l<1){c.strokeStyle=`rgba(120,200,255,${1-l})`;c.beginPath();c.moveTo(p.x*w,p.y*h);c.lineTo(q.x*w,q.y*h);c.stroke()}}})}],
clock:['Đồng hồ',(c,w,h,t)=>{bg(c,w,h,`hsl(${t*4%360},35%,12%)`);const n=new Date();c.fillStyle='#fff';c.textAlign='center';c.font=`200 ${w/5}px sans-serif`;c.fillText(n.toLocaleTimeString('vi-VN'),w/2,h/2);c.font=`${w/22}px sans-serif`;c.fillText(n.toLocaleDateString('vi-VN',{weekday:'long',day:'numeric',month:'long'}),w/2,h*.58);c.textAlign='left'}]
};
function player(cv){const c=cv.getContext('2d');let id,s={},t=0;return{set(i){id=i;s={};t=0},frame(d){t+=d;LIB[id][1](c,cv.width,cv.height,t,d,s)}}}"""
open("app/src/main/assets/lib.js", "w", encoding="utf-8").write(lib_js)

wall_html = '\x3cmeta charset=utf-8>\x3cbody style="margin:0;overflow:hidden;background:#000">\x3ccanvas id=cv>\x3c/canvas>\x3cscript src="lib.js">\x3c/script>\x3cscript>const q=new URLSearchParams(location.search),p=player(cv);p.set(q.get("id")||"space");let last=0,fps=+(q.get("fps")||30),sp=+(q.get("sp")||1);const fit=()=>{cv.width=innerWidth;cv.height=innerHeight};onresize=fit;fit();(function loop(now=0){requestAnimationFrame(loop);const el=now-last;if(el<1000/fps-2)return;last=now;p.frame(Math.min(el/1000,.1)*sp)})();\x3c/script>'
open("app/src/main/assets/wall.html", "w", encoding="utf-8").write(wall_html)

ui_html = '\x3cmeta charset=utf-8>\x3cmeta name=viewport content="width=device-width,initial-scale=1">\x3cstyle>body{margin:0;padding:16px;background:#181818;color:#eee;font:15px sans-serif}.bar{display:flex;gap:10px;margin-bottom:14px;align-items:center}select,input{padding:8px;background:#333;color:#fff;border:0;border-radius:6px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}.card{background:#282828;border-radius:10px;overflow:hidden}canvas{width:100%;aspect-ratio:9/16;display:block}.name{padding:8px;text-align:center;font-weight:bold}\x3c/style>\x3ch3>🖼️ Gar Live Wallpaper\x3c/h3>\x3cdiv class=bar>\x3clabel>Tốc độ \x3cb id=sv>1.0x\x3c/b>\x3cinput type=range id=sp min=.2 max=3 step=.1 value=1>\x3c/label>\x3cselect id=fps>\x3coption>15\x3coption selected>30\x3coption>60\x3c/select>\x3c/div>\x3cdiv class=grid id=g>\x3c/div>\x3cscript src="lib.js">\x3c/script>\x3cscript>sp.oninput=()=>sv.textContent=(+sp.value).toFixed(1)+"x";for(const [id,[name]] of Object.entries(LIB)){const d=document.createElement("div");d.className="card";const cv=document.createElement("canvas");cv.width=180;cv.height=320;const n=document.createElement("div");n.className="name";n.textContent=name;d.append(cv,n);g.append(d);const p=player(cv);p.set(id);for(let i=0;i<60;i++)p.frame(1/30);d.onclick=()=>App.apply(id,+sp.value,+fps.value);}\x3c/script>'
open("app/src/main/assets/ui.html", "w", encoding="utf-8").write(ui_html)

---

### Bước 2: Dán đoạn YAML ngắn gọn (23 dòng) vào `.github/workflows/build-android.yml`
Xóa sạch nội dung cũ trong `.github/workflows/build-android.yml` và dán đúng đoạn này vào rồi bấm **Commit changes**:

```yaml
name: Build Android APK
on:
  workflow_dispatch:
jobs:
  build:
    runs-on: ubuntu-22.04
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with:
          distribution: 'temurin'
          java-version: '17'
      - uses: android-actions/setup-android@v3
      - name: Build APK
        run: |
          sdkmanager "platforms;android-34" "build-tools;34.0.0"
          python3 make_android.py
          gradle wrapper --gradle-version 8.5
          ./gradlew assembleDebug
      - uses: actions/upload-artifact@v4
        with:
          name: Gar-Live-Wallpaper-Android-APK
          path: app/build/outputs/apk/debug/app-debug.apk
