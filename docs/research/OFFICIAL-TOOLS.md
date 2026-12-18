# بحث الأدوات الرسمية — Kling وHiggsfield

تاريخ الاطلاع المسجل: 2026-12-17؛ أضيفت مراجعة provenance في 2026-12-18. جميع الادعاءات أدناه من صفحات رسمية مباشرة. «موثق رسميًا» يثبت أن الميزة معلنة في الصفحة، لا أنها اختُبرت في حساب المستخدم أو أن الجودة مضمونة. أعد فحص claims بعد 90 يومًا، وبحلول 2027-03-17 لهذه اللقطة؛ أي claim أقدم من ذلك أو تعذر فتح مصدره يحمل حالة «غير متحقق أو غير مؤكد» إلى أن يُراجع.

## خلاصة قرار الإنتاج

- لتخطيط مشهد قتال قبل الفيديو: Popcorn ينتج تسلسل Storyboard صورًا حتى 8 إطارات؛ ليس مولد فيديو.
- لتحويل صورة مفتاحية إلى لقطة كاميرا قصيرة: DoP؛ يتطلب صورة، ويتيح presets للحركة/التأثير، ومدد 3 أو 5 ثوانٍ حسب صفحة المساعدة.
- لتصوير مشهد أطول مع إعدادات إخراج متعددة: Cinema Studio؛ لكن حد المدة المعلن متعارض بين صفحة المساعدة (30ث لـ4.0) وصفحة المنتج (حتى دقيقة). يجب فحص محدد الإصدار والحساب قبل تخطيط مدة نهائية.
- لإنتاج فيديو Kling عبر عناصر مرجعية متعددة: Kling 4.0 Omni. ولتوجيه مطوّل/متعدد اللقطات حتى 45ث مع first/last frame: Kling 4.5 Preview. الحدود من صفحات Kling الرسمية، ويجب التحقق من خيارات الحساب عند التنفيذ.
- لتحرير مقطع موجود دون إعادة توليده كاملًا: Editing Room، تعديلات على مقاطع مختارة من فيديو حتى 10 دقائق حسب صفحة المساعدة.
- MCP وCLI/Skills مساران آليان إلى الحساب؛ كلاهما يخصم رصيدًا دائمًا حسب صفحة MCP/CLI، لذا لم أستخدمهما في هذه المهمة.

## مصفوفة Higgsfield

| الأداة | ما تفعله | المدخلات/الناتج والحدود المعلنة | ما لا تثبته الوثيقة / الملاءمة |
|---|---|---|---|
| Cinema Studio | مساحة إخراج فيديو بمشاهد متعددة، كاميرا/عدسة/إضاءة/إيقاع، شخصيات ومواقع قابلة لإعادة الاستخدام، نماذج فيديو متعددة | صفحة المساعدة تصف 2.5، 3.0، 3.5، 4.0؛ 4.0: حتى 50 مرجعًا، حتى 30ث، Director’s Panel، References / Extend / Edit Video. صفحة المنتج الحالية تصف Native 4K، Montage Pacing، حتى دقيقة. | هذه مساحة إنتاج وليست وعدًا بأن كل نموذج داخلها يقبل الإعدادات نفسها. تعارض المدة والدقة بين صفحات المنتج والمساعدة يجعل الإصدار/الحساب/النموذج الفعلي لازمًا قبل التخطيط. لا يوجد اختبار حسابي هنا. |
| Popcorn | Storyboard مولّد بالصور، تسلسلات متماسكة بدل صور مستقلة | إدخال نص و/أو صور؛ حتى 8 إطارات؛ Manual لتوجيه كل إطار، Auto لتحويل وصف إلى تسلسل، Instadump لتحويل الصور إلى حزمة أسلوب. حتى 4 مراجع للـStoryboard. النسب تشمل 16:9 و9:16 وغيرها. الناتج صور متتابعة؛ تُمرر إلى نموذج فيديو لاحقًا. | ليس فيديو ولا يثبت توقيتًا حركيًا بين الإطارات. الاتساق المعلن داخل تسلسل صور لا يضمن هوية ثابتة عبر فيديو مولّد. الكلفة تظهر قبل التأكيد. |
| DoP (Director of Photography) | تحويل صورة واحدة إلى لقطة فيديو موجهة سينمائيًا عبر preset حركة/تأثير | صورة مفتاحية واحدة (PNG/JPG أو مولدة في التدفق)، وصف، preset من Effects / Basic Camera Control / Epic Camera Control / Catch the Pulse؛ مدة 3 أو 5 ثوانٍ، seed وsteps. الناتج لقطة قصيرة. | ليس text-to-video مستقلًا بحسب الدليل؛ هو image-to-video. الـpreset يحدد منطق الكاميرا، لا كوريغرافيا كاملة متعددة اللقطات. الجودة تتأثر بوضوح الصورة الأساسية. |
| Soul / Soul 2.0 / Soul Cinema | توليد صور بتوجهات جمالية، مع عناصر هوية/لون/مراجع تختلف حسب الإصدار | Soul: presets وصور؛ Soul 2.0: preset أو Moodboard وSoul ID وSoul HEX؛ Soul Cinema: صورة سينمائية وSoul ID/HEX. عند إرفاق مرجع في Soul 2.0، حقل prompt يصبح غير متاح بحسب صفحة المساعدة. جودة 1.5K/2K، دفعة حتى 4 صور. | أداة صورة؛ لا تحرك مشهدًا. Moodboards حصرية لـSoul 2.0. Soul ID يثبت هوية شخص مدرّب عبر Soul family، لا يثبت شخصية أنمي مرسومة بالضرورة. |
| Canvas | لوحة عقد لتوصيل خطوات/نماذج على مسار بصري واحد أو متوازٍ | Prompt node → generation node → output إلى node لاحق؛ مراجع صور/صوت وأصول محفوظة؛ مقارنة مخرجات وحفظ قالب وتعاون. بناء العقد مجاني؛ التوليد يخصم الرصيد. | ليس محرر Timeline تقليديًا ولا يلغي قيود كل نموذج. صورة موصولة مباشرة إلى Kling تعامل كـStart Frame؛ مرجع عنصر لشخصية Kling يحتاج إنشاء Element ثم وسمه في prompt. Unlimited لا يسري على Canvas. |
| Editing Room | تعديل لحظات مختارة من فيديو موجود، مع إبقاء بقية الفيديو كما هي قدر الإمكان | فيديو حتى 10 دقائق؛ تحديد لحظة/مقطع ثم Swap person/object/location، Move camera، Change angle، Edit with prompt، Relight، Upscale، FPS Boost. أدوات اللقطة عادة 2–45ث، بعض الأدوات 1ث–10د. ناتج فيديو معدل وقابل للمقارنة/التصدير. | كل تعديل هو توليد جديد وقد يغير عناصر إضافية؛ المساعدة توصي بتقصير المقطع ومقارنة النتيجة. يستخدم رصيدًا. لا يثبت دقة تطابق الإطار خارج المنطقة المعدلة. |
| MCP | واجهة وكلاء محادثة لطلب توليد صور/فيديو/شخصيات/صوت من حساب Higgsfield | اتصال OAuth إلى الحساب؛ لا API key؛ أصول للـAssets؛ عنوان رسمي `https://mcp.higgsfield.ai/mcp`. | **يخصم credits دائمًا** حتى لو كان الويب يشمل Unlimited/free gens. ليس API المطور. لم يُستدعَ هنا. |
| CLI + Skills | تكامل وكلاء البرمجة عبر Skills محددة البنية | بحسب الدليل: `npx skills add higgsfield-ai/skills`، `higgsfield auth login`، ثم استدعاء skill generate أو soul أو product-photoshoot. لا API key. | يخصم الرصيد القياسي، ولا يطبق Unlimited/free generations. الدليل يذكر واجهات/نماذج لكنه لا يثبت نجاحًا في هذا الحساب. لم يُشغّل. |
| Model catalog / API | قائمة النماذج والأسعار والتوليد البرمجي | الموقع والكتالوج الرسمي يبينان نماذج ومسارات T2V/I2V/Finalize وأسعار Kling 4.5 المنشورة سابقًا. | كتالوج النماذج لا يساوي مخطط API كاملًا. مسار `/api` الذي جُرّب سابقًا أعاد 404؛ schema لـKling 4.5 لا يزال غير مؤكد. |

## DoP مقابل Popcorn مقابل Cinema Studio مقابل Editing Room

| الحاجة | الأداة | لماذا |
|---|---|---|
| عدة صور Storyboard لتثبيت ترتيب اللحظات | Popcorn | تسلسل حتى 8 إطارات قبل التحريك |
| تحريك صورة واحدة بحركة كاميرا/تأثير جاهز | DoP | I2V قصير مع preset يحدد الحركة |
| إخراج مشهد multi-shot مع إعدادات كاميرا/إضاءة وشخصيات | Cinema Studio | مساحة إخراج ومراجع ومشاهد؛ تحقق من حد الإصدار الحالي |
| إصلاح جزء من فيديو متولد أو تغيير زاوية/إضاءة | Editing Room | تحرير موضعي لمقطع موجود مع أدوات متخصصة |
| توصيل هذه الخطوات بصريًا وإعادة استخدام المسار | Canvas | orchestration بالعقد؛ كل عقدة توليد تستهلك credits |

## Kling — ما ثبت من الصفحات الرسمية

### Kling 4.5 Preview

المصدر الرسمي: `https://kling.ai/feature/ai-video-generator` و`https://kling.ai/feature/kling-4-5-preview`.

- 3–45 ثانية في طلب واحد، قابلة للزيادة ثانية بثانية.
- prompt حتى 16,000 tokens.
- Text-to-video أو Keyframes بصيغة أول إطار أو أول + آخر إطار؛ الدليل الرسمي يقول استخدم 4.0 إذا احتجت keyframes أكثر أو مراجع Omni.
- Multi-shot من prompt واحد أو لقطة مستمرة.
- صوت أصلي، مؤثرات، موسيقى، وحوار بلغات متعددة؛ يحدد prompt من يتحدث وما اللغة/النبرة، لكن هذا وصف قدرة رسمية لا ضمان مزامنة/جودة.
- 480p Draft؛ 1080p حسب الحساب. الصفحة تسوّق إنشاء 4.5 Preview حتى 45ث.
- الموقع يوجّه إلى 4.0 عند الحاجة إلى Omni reference أو مراجع بصرية متعددة.
- لا تدعم صفحة 4.5 الرسمية التي قرأناها Omni في هذا المسار. لا أستنتج غياب كل إمكان مرجعي في كل واجهة/تحديث خارج الصفحة.

### Kling 4.0

المصدر الرسمي: `https://kling.ai/quickstart/kling-4-model-user-guide`.

- 3–30ث، حتى 8,000 tokens، 720p/1080p/4K، aspect ratios معلنة، وصوت ثنائي القناة.
- وضعان لا يُجمعان في طلب واحد: Omni Reference (صور/فيديو/عناصر/voice profile) وKeyframes (حتى 10 keyframes بحسب الدليل).
- حد Omni: حتى 10 صور، 5 فيديوهات بإجمالي حتى 30ث، حتى 7 عناصر، مع سقف 15 مدخلًا إجماليًا؛ الفيديوهات المرجعية/المعدلة/عناصر الفيديو تشترك في quota الفيديو.
- يدعم multi-shot، وتوجيهًا زمنيًا، وتحرير فيديو باستخدام عبارة `Edit @Video1` مع وصف التغيير؛ `Reference @Video1` لتوجيه الحركة/الكاميرا ليس أمر تحرير.
- يمكن أن يستخدم مراجع منفصلة للشخصية، المكان، الحركة، والكاميرا بشرط تحديد وظيفة كل أصل نصيًا.
- امتداد 4.0 حتى دقيقتين و10-bit HDR مذكوران بوصفهما `Coming soon` في دليل Kling؛ لا يُعاملان كمتاحين من هذا المصدر.

### Kling image generation / motion control / variants

- الصفحة الرسمية الحالية تعرض أدوات منفصلة لـImage Generation وMotion Control وAI Video Editing، لكنها لا تثبت في الصفحة التي قرأناها أن كل أداة جزء من 4.5 Preview.
- دليل Kling 4.0 يثبت I2V، Omni، keyframes، وvideo editing ضمن **4.0**.
- توجد صفحة رسمية لـKling Image 4.0 لكن طلب فتحها فشل باتصال؛ لا أنقل مواصفاتها في هذا الملف.
- لم أتحقق من حدود Motion Control أو Video Extension الحالي خارج دليل 4.0. الامتداد الطويل ورد كـComing soon في دليل 4.0.
- الحفاظ على الشخصية/التوقيت/الاصطدام: claims تسويقية عن الثبات ليست قياس جودة؛ يلزم Draft ومراجعة فعلية، ولم يُجرَ توليد هنا.

## حدود البحث الحالي

- صفحات الرسمية تتغير، وCinema Studio 4.0 تعطي معلومات متعارضة عن المدة: صفحة المساعدة ≤30ث، صفحة المنتج تقول حتى دقيقة وNative 4K. نحتاج قراءة محدد الإصدار الفعلي أو رد رسمي محدّث قبل تخطيط production.
- صفحة DoP تسميه proprietary model وتقول إن قائمة الموديلات تعرضه باسم `Higgsfield Standard`; يلزم فحص الواجهة لتفسير اسم النموذج الحالي، ولم يُسجل دخول أو توليد.
- Popcorn وDoP وEditing Room وCinema Studio موثقة رسميًا، لكن لم تُختبر داخل حساب المستخدم.
- لم يُبحث كل أداة Higgsfield ولا أدوات الطرف الثالث في هذه المرحلة.

## الروابط التي قُرئت مباشرة

### Higgsfield

- https://higgsfield.ai/creator-hub/help-center
- https://higgsfield.ai/creator-hub/help-center/tools/which-higgsfield-tool-should-i-use
- https://higgsfield.ai/creator-hub/help-center/tools/how-do-i-use-cinema-studio
- https://higgsfield.ai/cinematic-video-generator
- https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-popcorn
- https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-dop
- https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-soul-to-generate-images
- https://higgsfield.ai/creator-hub/help-center/tools/how-do-i-use-editing-room
- https://higgsfield.ai/creator-hub/help-center/tools/how-do-i-use-canvas
- https://higgsfield.ai/creator-hub/help-center/integrations/what-is-higgsfield-mcp
- https://higgsfield.ai/creator-hub/help-center/integrations/how-do-i-access-higgsfield-via-cli
- https://higgsfield.ai/apps

### Kling

- https://kling.ai/feature/ai-video-generator
- https://kling.ai/quickstart/kling-4-model-user-guide
- https://kling.ai/quickstart/kling-image-4-user-guide (تعذر جلب الصفحة بسبب transport error)

## Source status labels

- `VERIFIED OFFICIAL DOCUMENTATION`: حقائق المنتج المذكورة أعلاه كصفحات رسمية منشورة.
- `REASONED INFERENCE`: اختيار الأداة الأفضل للمشهد من توزيع وظائفها الرسمية.
- `UNVERIFIED OR UNCERTAIN`: الإتاحة في حساب محدد، حدود كل account، الجودة الفعلية، وتناقضات Cinema Studio.
