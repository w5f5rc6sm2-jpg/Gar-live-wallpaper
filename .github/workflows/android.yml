            String[] fpsList = {"15 FPS (Siêu tiết kiệm pin)", "30 FPS (Cân bằng mượt)", "60 FPS (Tối đa)"};
            int[] fpsDelays = {66, 33, 16};
            spFps.setAdapter(new ArrayAdapter<>(this, android.R.layout.simple_spinner_dropdown_item, fpsList));
            spFps.setSelection(prefs.getInt("fps_idx", 1));
            spFps.setOnItemSelectedListener(new AdapterView.OnItemSelectedListener() {
                public void onItemSelected(AdapterView<?> p, View v, int pos, long id) {
                    prefs.edit().putInt("fps_idx", pos).putInt("delay", fpsDelays[pos]).apply();
                }
                public void onNothingSelected(AdapterView<?> p) {}
            });
            root.addView(spFps);

            // Nút áp dụng hình nền động ra màn hình chính
            Button btnApply = new Button(this);
            btnApply.setText("ĐẶT LÀM HÌNH NỀN ĐỘNG");
            btnApply.setBackgroundColor(Color.parseColor("#2563eb"));
            btnApply.setTextColor(Color.WHITE);
            LinearLayout.LayoutParams applyLp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            applyLp.setMargins(0, 48, 0, 0);
            btnApply.setLayoutParams(applyLp);
            btnApply.setOnClickListener(v -> {
                Intent intent = new Intent(WallpaperManager.ACTION_CHANGE_LIVE_WALLPAPER);
                intent.putExtra(WallpaperManager.EXTRA_LIVE_WALLPAPER_COMPONENT,
                    new ComponentName(this, EngineService.class));
                startActivity(intent);
            });
            root.addView(btnApply);

            setContentView(scroll);
            refreshPreview();
        }

        private TextView makeLabel(String text) {
            TextView tv = new TextView(this);
            tv.setText(text);
            tv.setTextColor(Color.parseColor("#e2e8f0"));
            tv.setTextSize(14);
            tv.setPadding(0, 12, 0, 8);
            return tv;
        }

        private void refreshPreview() {
            int mode = prefs.getInt("mode", 0);
            float spd = prefs.getFloat("speed", 1.0f);
            String uri = prefs.getString("media_uri", "");
            previewWeb.loadDataWithBaseURL(null, buildWallpaperHtml(mode, spd, uri), "text/html", "UTF-8", null);
        }

        @Override
        protected void onActivityResult(int requestCode, int resultCode, Intent data) {
            super.onActivityResult(requestCode, resultCode, data);
            if (requestCode == PICK_MEDIA_CODE && resultCode == RESULT_OK && data != null) {
                Uri uri = data.getData();
                if (uri != null) {
                    getContentResolver().takePersistableUriPermission(uri, Intent.FLAG_GRANT_READ_URI_PERMISSION);
                    prefs.edit().putString("media_uri", uri.toString()).putInt("mode", 8).apply();
                    refreshPreview();
                }
            }
        }
    }

    // 3. TRÁI TIM CHẠY NGẦM HÌNH NỀN ĐỘNG (TỰ ĐÓNG BĂNG KHI ẨN MÀN HÌNH CHÍNH)
    public static class EngineService extends WallpaperService {
        @Override
        public Engine onCreateEngine() {
            return new GarEngine();
        }

        private class GarEngine extends Engine {
            private WebView webView;
            private final Handler handler = new Handler(Looper.getMainLooper());
            private boolean visible = true;
            private int lastMode = -1;
            private float lastSpeed = -1f;
            private String lastUri = "";

            private final Runnable renderLoop = new Runnable() {
                @Override
                public void run() {
                    SharedPreferences prefs = getSharedPreferences("gar_cfg", Context.MODE_PRIVATE);
                    int mode = prefs.getInt("mode", 0);
                    float spd = prefs.getFloat("speed", 1.0f);
                    String uri = prefs.getString("media_uri", "");
                    int delay = prefs.getInt("delay", 33);

                    if (webView != null && (mode != lastMode || spd != lastSpeed || !uri.equals(lastUri))) {
                        lastMode = mode;
                        lastSpeed = spd;
                        lastUri = uri;
                        webView.loadDataWithBaseURL(null, buildWallpaperHtml(mode, spd, uri), "text/html", "UTF-8", null);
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
                s.setAllowFileAccess(true);
                s.setMediaPlaybackRequiresUserGesture(false);
            }

            @Override
            public void onVisibilityChanged(boolean visible) {
                this.visible = visible;
                handler.removeCallbacks(renderLoop);
                if (visible) {
                    if (webView != null) webView.onResume();
                    handler.post(renderLoop);
                } else {
                    if (webView != null) webView.onPause();
                }
            }

            @Override
            public void onSurfaceDestroyed(SurfaceHolder holder) {
                super.onSurfaceDestroyed(holder);
                visible = false;
                handler.removeCallbacks(renderLoop);
                if (webView != null) webView.destroy();
            }
        }
    }
}
