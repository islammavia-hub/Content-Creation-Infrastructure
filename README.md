<div dir="rtl">

# البنية التحتية لصناعة المحتوى

مستودع واحد يجمع الأدوات المجانية ومفتوحة المصدر التي تحتاجها لصناعة فيديو كامل: من الفكرة إلى الملف النهائي.

لا اشتراكات، ولا خدمات مدفوعة، ولا مفاتيح API إجبارية. كل شيء يعمل على جهازك.

---

## خط الإنتاج: كيف تعمل الأدوات معاً

<pre dir="ltr">
  [1] Scripts            ->  [2] Audio               ->  [3] Visuals        ->  [4] Video_Automation
      local LLM writes       TTS voice over              image generation       assembly: FFmpeg + MoviePy
      the script             noise cleanup               background removal     auto cuts + subtitles
                             Whisper -> timings

  script.txt             ->  voice.wav + voice.srt   ->  frames/001.jpg ... ->  final.mp4
</pre>

الفكرة العملية: كل مرحلة تُنتج ملفاً على القرص، والمرحلة التالية تقرأه. لا يوجد "سحر" مخفي بين المراحل، وهذا ما يجعل الإصلاح سهلاً: لو خرج الصوت سيئاً تعيد المرحلة الثانية فقط، ولا تعيد كتابة السكربت.

- **السكربت** يُخرج ملف نصي بسيط (`.txt` أو `.md`).
- **الصوت** يُخرج ملف `.wav` أو `.mp3` بالإضافة إلى ملف توقيتات `.srt` من Whisper.
- **الصور** تُخرج صوراً بصيغة `.png` بمقاس محدد (مثلاً 1080×1920 للريلز).
- **التجميع** يأخذ الصوت والصور والتوقيتات ويُخرج `.mp4`.

---

## المجلدات

| المجلد | ماذا يفعل | الأدوات الأساسية |
| --- | --- | --- |
| [Scripts](./Scripts) | توليد الأفكار وكتابة السكربت والعناوين | Ollama، Open WebUI، llama.cpp، Jan |
| [Audio](./Audio) | تعليق صوتي، تنظيف، تفريغ الكلام وتوقيتاته | Kokoro، Piper، Chatterbox، DeepFilterNet، Whisper |
| [Visuals](./Visuals) | توليد الصور، إزالة الخلفية، معالجة وتحسين الصور | ComfyUI، InvokeAI، rembg، IOPaint، ImageMagick |
| [Video_Automation](./Video_Automation) | المونتاج الآلي، الترجمة المدمجة، تجميع الفيديو | FFmpeg، MoviePy، auto-editor، Whisper |

وفي الملف [WORKFLOWS.md](./WORKFLOWS.md) ثلاثة قوالب سير عمل جاهزة تمشي من أول خطوة لآخر خطوة.

---

## المتطلبات الأساسية

1. **Python 3.10 أو أحدث**: `python3 --version`
2. **FFmpeg**: الأداة التي يعتمد عليها كل شيء تقريباً في الصوت والفيديو.
   - Ubuntu/Debian: `sudo apt install ffmpeg`
   - macOS: `brew install ffmpeg`
   - Windows: `winget install Gyan.FFmpeg`
3. **مساحة على القرص**: 10 جيجابايت على الأقل (نماذج الصور تأخذ مساحة أكبر).
4. **كارت رسوميات (GPU) اختياري**: يسرّع توليد الصور والتفريغ كثيراً، لكن أغلب الأدوات تعمل على المعالج وحده ببطء معقول. كل أداة في هذا المستودع تعمل بدون GPU، فقط أبطأ.

---

## البداية السريعة

```bash
# 1. تأكد من FFmpeg
ffmpeg -version

# 2. جهّز بيئة بايثون
python3 -m venv venv
source venv/bin/activate          # على ويندوز: venv\Scripts\activate
pip install faster-whisper moviepy pillow

# 3. نصّب نموذج لغوي محلي للكتابة
#    (التفاصيل في مجلد Scripts)
curl -fsSL https://ollama.com/install.sh | sh
ollama run qwen2.5:7b

# 4. ابدأ من القالب الأول
#    افتح WORKFLOWS.md واختر "فيديو شرح بصوت تعليق"
```

---

## قاعدة مهمة عن التكلفة

كل الأدوات هنا مجانية ومفتوحة المصدر. لكن انتبه لثلاث نقاط:

- **الإنترنت**: التنزيل الأول للنماذج يحتاج إنترنت. بعد ذلك العمل نفسه يعمل أوفلاين.
- **التراخيص**: بعض الأدوات مفتوحة المصدر بترخيص يسمح بالاستخدام التجاري (MIT أو Apache 2.0)، وبعضها يمنع البيع (ترخيص غير تجاري). كل أداة في هذا المستودع مذكور ترخيصها في ملف مجلدها، فاقرأه قبل الاستخدام التجاري.
- **لا شيء هنا يحتاج بطاقة بنكية**.

</div>
