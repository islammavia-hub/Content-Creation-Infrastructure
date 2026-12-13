<div dir="rtl">

# قوالب سير عمل جاهزة

ثلاثة سيناريوهات كاملة، من أول أمر لآخر ملف. انسخ الأوامر بالترتيب.

جهّز مجلد عمل واحداً لكل فيديو:

```bash
mkdir -p ~/projects/video-01 && cd ~/projects/video-01
mkdir -p frames audio out
```

---

## سير العمل 1: فيديو شرح بصوت تعليق (الأكثر استخداماً)

**المخرَج:** فيديو رأسي 1080×1920 بصوت تعليق وترجمة محروقة.

### الخطوة 1: السكربت
استخدم الأمر رقم 3 في [Scripts/ideas-prompts-ar.md](./Scripts/ideas-prompts-ar.md)، واحفظ الناتج:

```bash
nano script.txt      # سطر واحد لكل جملة، بدون عناوين
```

### الخطوة 2: الصوت
```bash
# TTS محلي: مثال بـ Kokoro (راجع Audio/README.md لبقية الخيارات)
kokoro-tts script.txt audio/voice.wav --voice af_heart --speed 1.0

# نظّف الصوت لو كان مسجّلاً بميكروفون
# deepFilter audio/voice.wav -o audio/cleaned/

# وحّد الصيغة
ffmpeg -y -i audio/voice.wav -ar 16000 -ac 1 audio/voice16k.wav
```

### الخطوة 3: التوقيتات
```bash
whisper-cli -m models/ggml-medium.bin -f audio/voice16k.wav -osrt -l ar -of audio/voice
# الناتج: audio/voice.srt
```

راجع الترجمة سريعاً في Subtitle Edit قبل المتابعة. خمس دقائق مراجعة توفّر ساعة إصلاح.

### الخطوة 4: الصور
```bash
# وصف المشاهد: استخدم الأمر رقم 7 في Scripts/ideas-prompts-ar.md
# ثم ولّد الصور في ComfyUI أو InvokeAI، وضعها في images/

i=1
for f in images/*.jpg; do
  magick "$f" -resize 1080x1920^ -gravity center -extent 1080x1920 \
    "frames/$(printf '%03d' $i).jpg"
  i=$((i+1))
done
```

### الخطوة 5: التجميع
```bash
pip install "moviepy>=2.0"
python Video_Automation/template_build_video.py \
  --images frames --audio audio/voice.wav --srt audio/voice.srt \
  --out out/final.mp4 --size 1080x1920
```

المخرَج: `out/final_subbed.mp4`.

---

## سير العمل 2: من صورة أو مشهد مولّد إلى فيديو قصير

مناسب لو عندك صورة واحدة قوية أو مشهد مولّد وتريد فيديو 20 ثانية بحركة خفيفة.

```bash
# 1. حركة تكبير بطيئة (Ken Burns) على صورة واحدة
ffmpeg -y -loop 1 -i frames/001.jpg -i audio/voice.wav \
  -filter_complex "[0:v]scale=1350:2400,zoompan=z='min(zoom+0.0006,1.15)':d=25*20:s=1080x1920:fps=25[v]" \
  -map "[v]" -map 1:a -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest \
  out/kenburns.mp4

# 2. حرق الترجمة
ffmpeg -y -i out/kenburns.mp4 \
  -vf "subtitles=audio/voice.srt:force_style='FontName=Arial,FontSize=22,Outline=2'" \
  -c:a copy out/final_subbed.mp4
```

---

## سير العمل 3: فيديو طويل ← عدة مقاطع قصيرة

مناسب لو عندك تسجيل طويل (بث أو مقابلة) وتريد تقطيعه لمقاطع منشورة.

```bash
# 1. حذف الصمت والفواصل تلقائياً (auto-editor)
pip install auto-editor
auto-editor input.mp4 --edit audio:threshold=4% -o out/cut.mp4

# 2. تقطيع وتجهيز نسخ عمودية
chmod +x Video_Automation/template_batch_shorts.sh
Video_Automation/template_batch_shorts.sh out/cut.mp4 60 out/shorts

# 3. ترجمة كل مقطع على حدة
for f in out/shorts/*_vertical.mp4; do
  ffmpeg -y -i "$f" -ar 16000 -ac 1 "${f%.mp4}.wav"
  whisper-cli -m models/ggml-medium.bin -f "${f%.mp4}.wav" -osrt -l ar -of "${f%.mp4}"
done
```

---

## قائمة تحقق قبل النشر

- [ ] الترجمة مراجعة بشرياً (أخطاء Whisper في الأسماء والأرقام شائعة).
- [ ] الصوت موحّد المستوى بين المقاطع.
- [ ] المقاس صحيح للمنصة (1080×1920 رأسي، 1920×1080 أفقي).
- [ ] أول 3 ثوانٍ تعمل بدون صوت أيضاً (كثيرون يشاهدون صامتين).
- [ ] لا موسيقى محمية بحقوق في الخلفية.
- [ ] تراخيص الصور والنماذج المستخدمة تسمح بالاستخدام التجاري إن كان الفيديو تجارياً.

</div>
