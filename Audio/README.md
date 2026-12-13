<div dir="rtl">

# 2) Audio: الصوت والكلام

ثلاث وظائف مختلفة، وكلها مجانية:

1. **تعليق صوتي (TTS)**: تحويل السكربت إلى صوت بشري.
2. **تنظيف الصوت**: إزالة الضوضاء والصدى من تسجيلك أنت.
3. **تفريغ الكلام (Whisper)**: تحويل الصوت إلى نص مع توقيتات دقيقة، وهذا هو أساس الترجمة لاحقاً.

---

## أولاً: تعليق صوتي (TTS)

### Kokoro
- الرابط: https://github.com/hexgrad/kokoro
- الترخيص: Apache 2.0
- الوظيفة: نموذج تحويل نص إلى كلام صغير وسريع، بجودة عالية، ويدعم عدة لغات. من أفضل الخيارات للبدء لأنه خفيف.
- التثبيت: `pip install kokoro soundfile`
- يدعم العربية؟ راجع صفحة النموذج للتأكد من اللغات المدعومة في الإصدار الحالي قبل الاعتماد عليه للسكربت العربي.

### Piper
- الرابط: https://github.com/rhasspy/piper
- الترخيص: MIT
- الوظيفة: TTS سريع جداً، يعمل على أجهزة ضعيفة وحتى Raspberry Pi، بأصوات متعددة قابلة للتنزيل.
- مناسب لو: تريد سرعة عالية وملفات صغيرة.

### Chatterbox (من Resemble AI)
- الرابط: https://github.com/resemble-ai/chatterbox
- الترخيص: MIT
- الوظيفة: TTS متعدد اللغات مع إمكانية استنساخ الصوت من عيّنة قصيرة.
- تنبيه: استنساخ صوت شخص آخر بدون إذنه مسألة قانونية وأخلاقية. استنسخ صوتك أنت فقط.

### Audacity
- الرابط: https://github.com/audacity/audacity
- الترخيص: GPL-2.0
- الوظيفة: محرر صوت رسومي مجاني. استخدمه للتقطيع والتنظيف اليدوي وتوحيد مستوى الصوت قبل التجميع.

---

## ثانياً: تنظيف الصوت

### DeepFilterNet
- الرابط: https://github.com/Rikorose/DeepFilterNet
- الترخيص: MIT / Apache 2.0
- الوظيفة: إزالة ضوضاء الخلفية من التسجيل الصوتي بجودة عالية، من سطر أوامر واحد.
- مثال:
  ```bash
  deepFilter input.wav -o cleaned/
  ```

### Demucs
- الرابط: https://github.com/facebookresearch/demucs
- الترخيص: MIT
- الوظيفة: فصل الأغنية أو التسجيل إلى مسارات: غناء، طبول، باص، وباقي الآلات. مفيد لاستخراج الموسيقى فقط، أو لتنقية تعليق صوتي مسجّل في مكان مزدحم.

---

## ثالثاً: تفريغ الكلام والتوقيتات (Whisper)

هذه أهم مرحلة في السلسلة: هي التي تُنتج ملف `.srt` الذي يبني عليه الفيديو كله (ترجمة + توقيت الصور).

### faster-whisper
- الرابط: https://github.com/SYSTRAN/faster-whisper
- الترخيص: MIT
- الوظيفة: نسخة Whisper أسرع وأخف بكثير من الأصلية، بنفس الدقة تقريباً. الخيار الافتراضي الموصى به.
- التثبيت: `pip install faster-whisper`
- مثال:
  ```python
  from faster_whisper import WhisperModel
  model = WhisperModel("medium", device="cpu", compute_type="int8")
  segments, info = model.transcribe("voice.wav", language="ar", word_timestamps=True)
  for s in segments:
      print(f"[{s.start:.2f} -> {s.end:.2f}] {s.text}")
  ```

### WhisperX
- الرابط: https://github.com/m-bain/whisperX
- الترخيص: BSD-4-Clause
- الوظيفة: نفس Whisper لكن مع محاذاة كلمات دقيقة (word-level alignment) وفصل المتحدثين (diarization). استخدمه لو تحتاج ترجمة تظهر كلمة بكلمة، أو فيديو فيه أكثر من متحدث.

### whisper.cpp
- الرابط: https://github.com/ggml-org/whisper.cpp
- الترخيص: MIT
- الوظيفة: تنفيذ Whisper بلغة C++ يعمل بدون بايثون، على المعالج وحده وبسرعة جيدة. يعطيك ملف `.srt` بأمر واحد:
  ```bash
  ./main -m models/ggml-medium.bin -f voice.wav -osrt -l ar
  ```

### openai/whisper (النسخة الأصلية)
- الرابط: https://github.com/openai/whisper
- الترخيص: MIT
- الوظيفة: المرجع الأصلي. أبطأ من faster-whisper، لكنه مفيد للمقارنة عند وجود مشكلة في نتيجة معينة.

---

## سلسلة الأوامر الكاملة (صوت → نص)

```bash
# 1. نظّف الصوت
deepFilter raw_voice.wav -o cleaned/

# 2. حوّل إلى صيغة موحّدة يعالجها كل شيء بسهولة
ffmpeg -i cleaned/raw_voice.wav -ar 16000 -ac 1 voice16k.wav

# 3. استخرج التوقيتات
whisper-cli -m models/ggml-medium.bin -f voice16k.wav -osrt -l ar
# الناتج: voice16k.srt
```

## كيف تصل المرحلة التالية

- ملف `voice.wav`: الصوت النهائي للتعليق.
- ملف `voice.srt`: التوقيتات.

هذان الملفان يكفيان لبناء فيديو كامل مع صور ثابتة في مجلد [Video_Automation](../Video_Automation). الصور نفسها تأتي من مجلد [Visuals](../Visuals).

</div>
