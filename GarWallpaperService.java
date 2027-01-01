package com.garnold.garlivewallpaper;

import android.service.wallpaper.WallpaperService;
import android.view.SurfaceHolder;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.graphics.Canvas;
import android.os.Handler;
import android.os.Looper;

public class GarWallpaperService extends WallpaperService {
    @Override
    public Engine onCreateEngine() {
        return new WebWallpaperEngine();
    }

    private class WebWallpaperEngine extends Engine {
        private WebView webView;
        private final Handler handler = new Handler(Looper.getMainLooper());
        private boolean visible = true;

        private final Runnable drawRunner = new Runnable() {
            @Override
            public void run() {
                drawFrame();
                if (visible) {
                    // Khóa khoảng 30 FPS (33ms) để siêu nhẹ pin
                    handler.postDelayed(this, 33);
                }
            }
        };

        @Override
        public void onCreate(SurfaceHolder surfaceHolder) {
            super.onCreate(surfaceHolder);
            webView = new WebView(GarWallpaperService.this);
            WebSettings settings = webView.getSettings();
            settings.setJavaScriptEnabled(true);
            settings.setAllowFileAccess(true);
            // Nạp giao diện Canvas/Video từ thư mục assets
            webView.loadUrl("file:///android_asset/wallpaper.html");
        }

        private void drawFrame() {
            SurfaceHolder holder = getSurfaceHolder();
            Canvas canvas = null;
            try {
                canvas = holder.lockCanvas();
                if (canvas != null && webView != null) {
                    webView.layout(0, 0, canvas.getWidth(), canvas.getHeight());
                    webView.draw(canvas);
                }
            } finally {
                if (canvas != null) {
                    holder.unlockCanvasAndPost(canvas);
                }
            }
        }

        @Override
        public void onVisibilityChanged(boolean visible) {
            this.visible = visible;
            handler.removeCallbacks(drawRunner);
            if (visible) {
                webView.onResume();
                handler.post(drawRunner);
            } else {
                webView.onPause(); // Dừng hẳn khi ẩn màn hình chính
            }
        }

        @Override
        public void onSurfaceDestroyed(SurfaceHolder holder) {
            super.onSurfaceDestroyed(holder);
            visible = false;
            handler.removeCallbacks(drawRunner);
            if (webView != null) webView.destroy();
        }
    }
}
