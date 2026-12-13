<div dir="rtl">

# 4) Video_Automation: التجميع والمونتاج والترجمة

هذه المرحلة تجمع كل ما سبق: صوت + صور + توقيتات ← فيديو نهائي، بأقل تدخل يدوي.

الأدوات هنا كلها مجانية ومفتوحة المصدر، وأغلبها يعمل من سطر الأوامر، أي أنها قابلة للتشغيل داخل سكربت واحد.

---

## الأدوات

### FFmpeg: الأساس
- الرابط: https://github.com/FFmpeg/FFmpeg
- الترخيص: LGPL-2.1 أو GPL-2.0 (حسب خيارات البناء)
- الوظيفة: محرك الصوت والفيديو الذي تعتمد عليه كل الأدوات الأخرى تقريباً. دمج، قص، تسريع، ضغط، حرق ترجمة، تغيير صيغة.
- التثبيت: `sudo apt install ffmpeg` أو `brew install ffmpeg`
- أوامر تحتاجها كثيراً:
  ```bash
  # دمج صوت مع صورة ثابتة
  ffmpeg -loop 1 -i cover.jpg -i voice.wav -c:v libx264 -tune stillimage \
         -c:a aac -shortest out.mp4

  # حرق الترجمة داخل الفيديو (نسخة محروقة لا يمكن إخفاؤها)
  ffmpeg -i out.mp4 -vf "subtitles=voice.srt:force_style='FontName=Arial,FontSize=22'" \
         -c:a copy out_subbed.mp4

  # تجهيز نسخة ريلز عمودية من فيديو أفقي
  ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a copy reel.mp4
  ```

### MoviePy: التجميع ببايثون
- الرابط: https://github.com/Zulko/moviepy
- الترخيص: MIT
- الوظيفة: مكتبة بايثون لبناء الفيديو برمجياً: تركيب مقاطع، إضافة نصوص، انتقالات، وموسيقى خلفية. تعمل فوق FFmpeg لكن بمنطق برمجي مفهوم.
- التثبيت: `pip install moviepy`
- قالب كامل جاهز في [template_build_video.py](./template_build_video.py)

### auto-editor: المونتاج الآلي
- الرابط: https://github.com/WyattBlue/auto-editor
- الترخيص: Unlicense (ملكية عامة)
- الوظيفة: يحذف الصمت والفواصل تلقائياً من التسجيل، فيقصّر الفيديو بدون تدخل يدوي.
- مثال:
  ```bash
  auto-editor raw.mp4 --edit audio:threshold=4% -o cut.mp4
  ```

### Whisper للترجمة
- الروابط: [faster-whisper](https://github.com/SYSTRAN/faster-whisper) و[whisper.cpp](https://github.com/ggml-org/whisper.cpp)
- الوظيفة: إنتاج ملف `.srt`. إذا أردت الترجمة كملف منفصل (يستطيع المشاهد إخفاءه) استخدم `-c:s mov_text`؛ وإذا أردت حرقها داخل الصورة استخدم فلتر `subtitles` في FFmpeg.

### Subtitle Edit
- الرابط: https://github.com/SubtitleEdit/subtitleedit
- الترخيص: GPL-3.0
- الوظيفة: برنامج رسومي لتصحيح ملفات الترجمة: إصلاح التوقيت، تقسيم السطور الطويلة، والترجمة عبر خدمة محلية.
- مهم عملياً: ناتج Whisper دائماً يحتاج مراجعة بشرية قصيرة. هذا البرنامج هو أسرع طريقة لذلك.

### yt-dlp
- الرابط: https://github.com/yt-dlp/yt-dlp
- الترخيص: Unlicense
- الوظيفة: تنزيل فيديوهات ومقاطع صوتية من مصادر متاحة للتنزيل. استخدمه فقط للمحتوى الذي تملك حق استخدامه.

### Remotion (اختياري، انتبه للترخيص)
- الرابط: https://github.com/remotion-dev/remotion
- الترخيص: "Remotion License" وليس مفتوح المصدر بالكامل: مجاني للأفراد والشركات الصغيرة، ويحتاج ترخيصاً مدفوعاً للشركات الكبيرة. إن كنت تصنع محتوى شخصياً فهو مجاني لك.
- الوظيفة: بناء فيديو بكود React، مفيد للفيديوهات ذات القوالب المتكررة (مثل فيديوهات بيانات أو عناوين متحركة).

### برامج تحرير رسومية مجانية (عند الحاجة للتدخل اليدوي)
- [Kdenlive](https://github.com/KDE/kdenlive) — GPL-3.0، محرر فيديو كامل ومفتوح المصدر.
- [Blender](https://github.com/blender/blender) — GPL، فيه محرر فيديو (VSE) وأدوات ثلاثية الأبعاد.

---

## القوالب الجاهزة في هذا المجلد

- [template_build_video.py](./template_build_video.py): يبني فيديو كامل من مجلد صور + ملف صوت + ملف ترجمة، بمقاس رأسي أو أفقي.
- [template_batch_shorts.sh](./template_batch_shorts.sh): يحوّل فيديو طويل إلى مقاطع قصيرة عمودية بمقاس موحّد.

## كيف تُغلق الدائرة

<pre dir="ltr">
  script.txt      ->  Audio: TTS   ->  voice.wav
                                      ->  Whisper        ->  voice.srt
  images/         ->  frames/001.jpg, frames/002.jpg ...
                                              |
                       MoviePy / FFmpeg  (images + voice + subtitles)
                                              |
                                          final.mp4
</pre>

</div>
