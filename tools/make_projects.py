"""Build one details page per project: projects/<slug>.html and en/projects/<slug>.html.

Run after tools/make_en.py (the header and footer are taken from projects.html in each language).
Text is (Arabic, English). Employer and client work stays at architecture level.
"""
import os, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://motasem20007204978.github.io'
T = {'problem': ('المشكلة', 'The problem'), 'built': ('ما عملته', 'What I did'), 'flow': ('سير العمل', 'Workflow'),
     'bugs': ('مشاكل حللتها', 'Problems solved'), 'fix': ('الحل', 'Fix'), 'issue': ('المشكلة', 'Problem'),
     'shots': ('صور', 'Screenshots'), 'back': ('كل المشاريع', 'All projects')}
EMPLOYER = ('خبرة عمل في MOHAMMED TARFA LIMITED. تُعرض على مستوى المعمارية فقط، بدون بيانات عملاء.',
            'Work experience at MOHAMMED TARFA LIMITED, shown at architecture level only, with no client data.')
CLIENT_SHOTS = ('عمل لعميل والكود خاص. الصور من تشغيل محلي ببيانات وهمية.', 'Client work with private code. Screenshots are from a local run with fictional data.')
CLIENT = ('عمل لعميل والكود خاص. تُعرض على مستوى المعمارية فقط.', 'Client work with private code, shown at architecture level only.')

P = {}
def add(slug, title, intro, **kw):
    P[slug] = dict(title=title, intro=intro, **kw)

add('alghommaria', ('منصة المدرسة الغمارية', 'Algommaryya School platform'),
    ('موقع مدرسي عربي حي: دروس ومكتبة وأخبار وألبومات وبحث عربي، بلوحة إدارة محتوى. أنا المطوّر الوحيد، متطوعاً.',
     'A live Arabic school website: lessons, library, news, albums and Arabic search, with a content admin. I am the only developer, as a volunteer.'),
    problem=('يحتاج فريق غير تقني إلى إدارة الموقع ورفع ملفات حتى 2 GB على سيرفر صغير، دون أن يكتب محرر أو وكيل ذكاء اصطناعي فوق عمل غيره.',
             'Non-technical staff must run the site and upload files up to 2 GB on one small server, without editors or AI agents overwriting each other.'),
    built=[('Redis cache-aside للصفحة الرئيسية: من 11 استعلاماً إلى صفر، على بيانات مولّدة.', 'Redis cache-aside for the homepage: from 11 queries to zero, on generated data.'),
           ('رفع متعدد الأجزاء من المتصفح مباشرة إلى S3 مع استئناف.', 'Resumable multipart upload from the browser straight to S3.'),
           ('خادم MCP يقترح فيه الوكيل المحتوى ولا يُنشر دون موافقة المسؤول.', "An MCP server where agents propose content and nothing goes live without approval."),
           ('بحث عربي بتطبيع النص وفهارس trigram.', 'Arabic search with text normalization and trigram indexes.')],
    flows=[(('الطلب', 'Request'), [('الزائر', 'Visitor'), ('Cloudflare', 'Cloudflare'), ('Nginx', 'Nginx'), ('Django', 'Django'), ('PostgreSQL و Redis', 'PostgreSQL and Redis')]),
           (('اقتراحات الوكيل', 'Agent proposals'), [('وكيل ذكاء اصطناعي', 'AI agent'), ('خادم MCP', 'MCP server'), ('طابور موافقة', 'Approval queue'), ('النشر', 'Publish')])],
    bugs=[('التنزيلات بلا حجم ولا شريط تقدّم.', 'Downloads showed no size or progress bar.', 'إيقاف ضغط Gzip في الـproxy الذي كان يحذف Content-Length.', 'Turned off proxy Gzip, which removed Content-Length.'),
          ('إعادة إرسال النموذج تنشئ صفاً مكرراً.', 'A resent form created a duplicate row.', 'طبقة idempotency.', 'Added an idempotency layer.'),
          ('تحديث عبر API قد يمحو تعديلاً أحدث.', 'An API update could overwrite a newer edit.', 'ETag و If-Match تحت قفل صف.', 'ETag and If-Match under a row lock.'),
          ('استيراد YouTube البطيء يحجز العامل كله.', 'A slow YouTube import blocked a whole worker.', '4 threads لكل worker ومهلة أطول.', '4 threads per worker and a longer timeout.'),
          ('بطاقات الألبومات تبطؤ مع كثرة الصور.', 'Album cards slowed as photos grew.', 'عدّ مرتبط و EXISTS وفهرس جزئي: من 130 ms إلى أقل من 1 ms محلياً.', 'Correlated count, EXISTS and a partial index: 130 ms to under 1 ms locally.')],
    shots=[('alghommaria-home.png', ('الصفحة الرئيسية، من نسخة محلية. صورة الأقصى: Godot13، ويكيميديا كومنز، CC BY-SA 4.0.', 'Homepage of a local copy. Al-Aqsa photo: Godot13, Wikimedia Commons, CC BY-SA 4.0.')),
           ('alghommaria-admin-dashboard.png', ('لوحة إدارة المحتوى', 'Content admin dashboard')),
           ('school-api-swagger.png', ('توثيق واجهة REST', 'REST API documentation')),
           ('alghommaria-load-test.png', ('اختبار تحمّل على نسخة محلية: 100 زائر متزامن، p95 يساوي 91 ms.', 'Load test on a local copy: 100 simultaneous visitors, 91 ms p95.')),
           ('alghommaria-album-query.png', ('استعلام الألبومات قبل وبعد، على بيانات مولّدة.', 'Album query before and after, on generated data.')), ('svc/06.jpg', ('صفحة عرض: المنصة الحية', 'Showcase: the live platform')), ('svc/01.jpg', ('توثيق الواجهة (Swagger)', 'API docs (Swagger)')), ('svc/11.jpg', ('لوحة إدارة المحتوى', 'Content dashboard')), ('svc/12.jpg', ('البحث العربي', 'Arabic search')), ('svc/13.jpg', ('على الجوال', 'On mobile')), ('svc/07.jpg', ('إعداد Docker Compose', 'Docker Compose setup')), ('svc/25.jpg', ('بوت تيليجرام لرفع الصور (محاكاة)', 'Telegram photo bot (simulation)')), ('svc/26.jpg', ('مراجعة الصور قبل النشر (محاكاة)', 'Photo review before publishing (simulation)')), ('svc/27.jpg', ('ربط الحساب (محاكاة)', 'Account linking (simulation)')), ('svc/28.jpg', ('البحث داخل البوت (محاكاة)', 'Search inside the bot (simulation)'))],
    links=[('https://alghommaria.org/', ('الموقع الحي', 'Live site'))])

add('dawak', ('منصة دواك', 'Dawak platform'),
    ('SaaS للبحث اللحظي عن الأدوية: يتعرّف على الدواء ويسأل الصيدليات القريبة عبر واتساب.',
     'A real-time medicine discovery SaaS: it recognizes the medicine and asks nearby pharmacies over WhatsApp.'),
    note=EMPLOYER,
    problem=('المريض لا يعرف أي صيدلية قريبة عندها الدواء، والصيدليات ترد في أوقات مختلفة ولأدوية مختلفة.', 'A patient does not know which nearby pharmacy has a medicine, and pharmacies answer at different times about different medicines.'),
    built=[('خط تعرّف على الأدوية باستخدام OpenAI و Anthropic.', 'A medicine recognition pipeline on the OpenAI and Anthropic SDKs.'),
           ('إرسال عبر WhatsApp Flows مع حجز ذري وعمليات متماثلة (Redis).', 'Dispatch over WhatsApp Flows with atomic claims and idempotent transitions (Redis).'),
           ('ترتيب الصيدليات حسب الموقع والمنطقة الزمنية.', 'Pharmacy ranking by location and time zone.'),
           ('مراقبة بـ OpenTelemetry و Prometheus وقواطع دارة.', 'OpenTelemetry, Prometheus and circuit breakers.')],
    bugs=[('رد عن دواء واحد يخفي الصيدلية عن البحث عن باقي الأدوية.', 'A reply about one medicine hid the pharmacy from searches for the others.', 'حالة لكل زوج (دواء، صيدلية).', 'State per (medicine, pharmacy).'),
          ('رد واتساب جزئي قد يمسح الردود السابقة.', 'A partial WhatsApp reply could erase earlier answers.', 'دمج الردود.', 'Replies are merged.'),
          ('الصيدليات تُسأل عن أدوية وُجدت.', 'Pharmacies were asked about medicines already found.', 'إرسال متتالٍ وحذف المؤكد من الرسائل غير المرسلة.', 'One-at-a-time dispatch; confirmed medicines dropped from unsent messages.'),
          ('فشل التحقق من توقيع الـwebhook.', 'Webhook signature verification failed.', 'التحقق من الجسم الخام قبل تحليله.', 'Verify the raw body before parsing.'),
          ('ربط الصيدليات بين النظامين.', 'Linking pharmacies between the two systems.', 'أزرار في لوحة الإدارة للمزامنة وتبديل النظام وجلب أوقات الدوام.', 'Admin actions to sync, switch backend and fetch working hours.')],
    images=[('dawak-search-flow.png', ('سير البحث عن الدواء', 'Medicine search flow')), ('dawak-admin-flow.png', ('ربط الصيدليات من لوحة الإدارة', 'Linking pharmacies from the admin'))],
    shots=[('dawak-search.jpg', ('بحث دواك عن الأدوية', 'Dawak medicine search'))],
    links=[('https://dawakapp.com/', ('dawakapp.com', 'dawakapp.com'))])

add('chmala', ('منصة Chmala', 'Chmala platform'),
    ('نظام للصيادلة متزامن مع دواك.', 'A system for pharmacists that stays in sync with Dawak.'), note=EMPLOYER,
    problem=('نظامان يحتاجان نفس بيانات الصيدليات دون أن يتعطل أحدهما بتعطل الآخر.', 'Two systems need the same pharmacy data without one failing when the other is down.'),
    built=[('مصادقة OTP و JWT.', 'OTP and JWT authentication.'), ('بحث trigram في PostgreSQL بفهارس GIN.', 'PostgreSQL trigram search with GIN indexes.'),
           ('جسر مزامنة مؤمَّن بـ HMAC مع دواك عبر Celery.', 'An HMAC-secured sync bridge with Dawak on Celery.')],
    bugs=[('حالة الفتح والإغلاق قد تكون خاطئة خارج منطقة زمنية ثابتة.', 'Open/closed status could be wrong outside one fixed time zone.', 'المنطقة الزمنية من إحداثيات الصيدلية، مع دعم أكثر من دوام.', "Time zone from the pharmacy's coordinates, with several shifts a day."),
          ('بقاء النظامين متزامنين حتى لو تعطّل أحدهما.', 'Keeping both systems in sync when one is down.', 'أحداث موقّعة في الخلفية مع إعادة محاولة، وحماية من الحلقة.', 'Signed background events with retries and an echo-loop guard.')],
    images=[('chmala-sync-flow.png', ('المزامنة بين Chmala ودواك', 'Sync between Chmala and Dawak'))],
    shots=[('chmala.jpg', ('شاشة اختيار اللغة', 'Language screen'))], links=[('https://chmala.com/', ('chmala.com', 'chmala.com'))])

add('techcare', ('منصة TechCare', 'TechCare platform'), ('منصة صحية بـ Django و Wagtail.', 'A health platform on Django and Wagtail.'),
    note=('خبرة عمل، تُعرض على مستوى المعمارية فقط.', 'Work experience, shown at architecture level only.'),
    problem=('منتج صحي قائم يحتاج صيانة أسهل، وتحليل الوجبة من صورة لمرضى السكري.', 'An existing health product needed easier maintenance, and meal analysis from a photo for people with diabetes.'),
    built=[('إعادة هيكلة المشروع لتسهيل الصيانة.', 'Restructured the project for maintainability.'), ('واجهة لتحليل صور الوجبات بـ Gemini.', 'A meal-photo analysis API using Gemini.'),
           ('تحسين الواجهة الأمامية وتطبيق توصيات تقرير SEO.', 'Improved the frontend and applied fixes from an SEO report.'), ('أداة جمع وصفات باستخراج متوازٍ.', 'A recipe scraper with parallel extraction.')],
    flows=[(('تحليل الوجبة', 'Meal analysis'), [('صورة الوجبة', 'Meal photo'), ('واجهة DRF', 'DRF API'), ('Gemini', 'Gemini'), ('مكونات وقيم غذائية ونصائح', 'Ingredients, nutrition, advice')])],
    shots=[('techcare.jpg', ('الصفحة الرئيسية', 'Home page'))], links=[('https://techcare.health/', ('techcare.health', 'techcare.health'))])

add('leads', ('نظام إدارة العملاء المحتملين', 'Leads management system'), ('سوق لبيانات العملاء المحتملين. دوري: مهندس Backend.', 'A leads data marketplace. My role: backend engineer.'), note=CLIENT_SHOTS,
    problem=('توزيع العملاء المحتملين على المشترين بعدل، دون تجاوز رصيد أحدهم أو حدّه اليومي، ودون بيانات مكررة أو مزيفة.', 'Share leads fairly among buyers without exceeding a balance or daily cap, and without duplicate or fake data.'),
    decisions=[('إنشاء ملف العميل ورصيده ومعاملاته في مهام Celery بعد نجاح الحفظ (on_commit).', 'Customer profile, balance and transactions are created in Celery tasks after the commit (on_commit).'), ('نشر الـlead تلقائياً في مهمة خلفية.', 'Leads are published automatically by a background task.')],
    built=[('توزيع بالتناوب يراعي رصيد العميل وحدّه اليومي.', 'Round-robin allocation that respects balance and daily cap.'), ('فحص جودة: التكرار، الـVPN، دولة الـIP مقابل الهاتف.', 'Quality checks: duplicates, VPN, IP country against phone.'),
           ('مصادقة OTP ولوحتا عميل وموظفين وإشعارات لحظية.', 'OTP auth, customer and staff panels, real-time notifications.')],
    flows=[(('رحلة الـlead', 'Lead journey'), [('وصول البيانات', 'Lead arrives'), ('فحص الجودة', 'Quality checks'), ('توزيع بالتناوب', 'Round-robin'), ('خصم الرصيد وإشعار', 'Charge and notify')])],
    shots=[('leads-admin.png', ('العملاء المحتملون في لوحة الإدارة، ببيانات وهمية', 'Leads in the admin, fictional data')), ('leads-prices.png', ('الأسعار حسب الدولة والمجال', 'Prices per country and field')), ('leads-swagger.png', ('توثيق الواجهة (Swagger)', 'API docs (Swagger)'))])

add('food-delivery', ('نظام توصيل الطعام', 'Food delivery system'), ('مطاعم وعملاء وتوصيل. دوري: مهندس Backend.', 'Restaurants, customers and deliveries. My role: backend engineer.'), note=CLIENT_SHOTS,
    problem=('مطاعم بفروع متعددة وعملاء وسائقون، وكل طلب يمر بالدفع والمطعم والتوصيل.', 'Restaurants with several branches, customers and drivers, with each order passing through payment, kitchen and delivery.'),
    decisions=[('الفرع الجديد يرث وجبات المطعم وأوقات دوامه داخل معاملة واحدة لكل منها.', 'A new branch inherits the restaurant meals and working hours, each inside a transaction.'), ('ترتيب الفروع يُخلط ويُخزَّن في Redis لمدة 24 ساعة.', 'The branch order is shuffled and cached in Redis for 24 hours.'), ('الإشعارات تُرسل بعد نجاح الحفظ (on_commit).', 'Notifications are sent after the commit (on_commit).')],
    built=[('قوائم وطلبات ومحافظ ودفع.', 'Menus, orders, wallets and payments.'), ('مصادقة OTP ومحادثات وإشعارات لحظية.', 'OTP auth, real-time chat and notifications.'),
           ('أضفت لاحقاً من عندي مراقبة بـ Prometheus و Alertmanager و Jaeger وتنبيهات Slack.', 'Later added, on my own, Prometheus, Alertmanager, Jaeger and Slack alerts.')],
    flows=[(('الطلب', 'Order'), [('العميل يطلب', 'Customer orders'), ('الدفع', 'Payment'), ('المطعم', 'Restaurant'), ('التوصيل', 'Delivery')])],
    shots=[('food-orders.png', ('الطلبات في لوحة الإدارة، ببيانات وهمية', 'Orders in the admin, fictional data')), ('food-meals.png', ('الوجبات', 'Meals')), ('food-branches.png', ('فروع المطاعم', 'Restaurant branches')), ('food-swagger.png', ('توثيق الواجهة (Swagger)', 'API docs (Swagger)'))])

add('azkar', ('تطبيق الأذكار', 'Azkar app'), ('أذكار وأوراد مع عدّاد وأوقات صلاة دون إنترنت.', 'Azkar with a tap counter and offline prayer times.'),
    problem=('العمل دون إنترنت، وتعديل النصوص دون إصدار تطبيق جديد.', 'Work offline, and fix texts without shipping a new app.'),
    built=[('القوائم تُبنى من JSON بإصدارات على S3.', 'Menus are built from versioned JSON on S3.'), ('تحديث اختياري ثم إجباري مع حماية البيانات.', 'Optional then required updates that protect saved data.'), ('اختبارات pytest وفحوص للإصدار.', 'pytest tests and release checks.')],
    flows=[(('المحتوى', 'Content'), [('محرر المحتوى', 'Editor'), ('JSON على S3', 'JSON on S3'), ('فحص دون تعطيل التشغيل', 'Non-blocking check'), ('التطبيق', 'App')])],
    bugs=[('ملف تالف قد يمنع التطبيق من الإقلاع.', 'A damaged file could stop startup.', 'حفظ ذري واسترجاع من التلف.', 'Atomic saves and recovery.'),
          ('شاشة البداية لا تُرسم حتى ينتهي التحميل.', 'The splash could not paint until loading finished.', 'التحميل في خيط خلفي.', 'Load in a background thread.'),
          ('سهما التالي والسابق معكوسان.', 'Next and previous arrows were swapped.', 'تصحيحهما لاتجاه RTL.', 'Fixed for right-to-left.')],
    shots=[('azkar-home.png', ('الرئيسية', 'Home')), ('azkar-tasbih.png', ('المسبحة', 'Tasbih counter')), ('azkar-city-picker.png', ('اختيار المدينة', 'City picker')), ('azkar-sections.png', ('الأحزاب والوظائف', 'Litanies section')), ('azkar-favorites.png', ('المفضلة', 'Favorites')), ('svc/20.jpg', ('التطبيق: الرئيسية والمسبحة', 'Home and tasbih')), ('svc/22.jpg', ('الموقع ومواقيت الصلاة', 'Location and prayer times')), ('svc/23.jpg', ('التخصيص', 'Customization'))],
    links=[('https://github.com/Motasem20007204978/azkar-ghommaryya', ('الكود على GitHub', 'Code on GitHub'))])

add('quran-center', ('نظام حضور وتقييم مركز القرآن', 'Quran center attendance and evaluation'), ('تطبيق أندرويد يعمل دون إنترنت للمعلمين والإدارة وأولياء الأمور.', 'An offline-first Android app for teachers, admins and parents.'),
    problem=('تسجيل الحضور والتقييم دون إنترنت، دون ضياع البيانات عند المزامنة.', 'Record attendance offline without losing data on sync.'),
    built=[('بنية DDD واضحة.', 'A clean DDD split.'), ('مزامنة ثنائية بين SQLite و PostgreSQL بمفاتيح UUID.', 'Two-way SQLite and PostgreSQL sync with UUID keys.'), ('إزالة N+1 (نحو 7 استعلامات لكل طالب).', 'Removed an N+1 pattern (about 7 queries per student).')],
    flows=[(('المزامنة', 'Sync'), [('الهاتف (SQLite)', 'Phone (SQLite)'), ('خيط المزامنة', 'Sync thread'), ('PostgreSQL', 'PostgreSQL')])],
    bugs=[('مزامنة فاشلة تظهر ناجحة ولا تُجلب الصفوف مجدداً.', 'A failed sync looked successful and rows were never refetched.', 'لا يتقدم وقت المزامنة إلا بنجاح السحبين.', 'Advance the sync time only when both pulls succeed.'),
          ('شاشة بيضاء عند الإقلاع.', 'White screen at startup.', 'العودة إلى إعادة بناء الصفحة.', 'Rebuild the page again.'),
          ('رابط التحديث لا يفتح.', 'The update link did not open.', 'استدعاء الواجهة غير المتزامنة وانتظارها.', 'Call and await the async API.')],
    shots=[('quran-login.png', ('الدخول (بيانات تجريبية)', 'Login (sample data)')), ('quran-admin.png', ('الإدارة', 'Admin')), ('quran-teacher.png', ('المعلم', 'Teacher')), ('svc/21.jpg', ('الأدوار الثلاثة، ببيانات تجريبية', 'The roles, with sample data'))])

add('rawdat', ('روضة المتون', 'Rawdat Al-Mutoon'), ('تطبيق Flutter للمتون العلمية، قيد التطوير ولم يُنشر. أبنيه بتوجيه أدوات الذكاء الاصطناعي ومراجعة مخرجاتها.', 'A Flutter app for classical texts, in development and not released. Built by directing AI coding tools and reviewing their output.'),
    problem=('الطالب يحتاج النص دون إنترنت، والنص الديني يجب ألا يصل دون مراجعة.', 'Students need the texts offline, and a religious text must not arrive unreviewed.'),
    bugs=[('قبل الإصدار: أي دفع إلى main يغيّر النصوص كان سينشرها على كل الهواتف.', 'Before release: any push to main that changed the texts would have published them to every phone.', 'النشر صار تشغيلاً يدوياً بعد المراجعة.', 'Publishing is now a manual run, after review.')],
    built=[('النصوص داخل التطبيق والصوت يُنزَّل.', 'Texts are bundled and audio is downloaded.'), ('تحديث موقّع بـ Ed25519 و SHA-256، مبني ومختبر ولم يُفعَّل بعد.', 'Ed25519 and SHA-256 signed updates, built and tested, not yet enabled.'), ('النشر يدوي بعد المراجعة.', 'Publishing is manual, after review.')],
    flows=[(('تحديث النصوص', 'Text updates'), [('مراجعة', 'Review'), ('نشر يدوي', 'Manual publish'), ('توقيع', 'Sign'), ('تحقق في التطبيق', 'Verify in app')])],
    shots=[('rawdat-concept.png', ('تصميم مبدئي بنصوص تجريبية، وليس لقطة من التطبيق.', 'Concept design with placeholder text, not a screenshot.'))])

add('notes', ('تطبيق ملاحظات بـ Flutter', 'Flutter notes app'), ('من مقرر Flutter الجامعي (2022).', 'From a university Flutter course (2022).'),
    problem=('مقرر جامعي: تطبيق يحفظ الملاحظات على الجهاز دون سيرفر.', 'A university course: an app that keeps notes on the device with no server.'),
    flows=[(('الملاحظة', 'Note'), [('القائمة', 'List'), ('التحرير', 'Editor'), ('SQLite', 'SQLite')])],
    built=[('ملاحظة بعنوان ومحتوى ولون.', 'Notes with title, body and colour.'), ('تخزين محلي بـ SQLite.', 'Local SQLite storage.')],
    shots=[('notes-list.png', ('القائمة', 'List')), ('notes-edit.png', ('التحرير', 'Editor'))],
    links=[('https://github.com/Motasem20007204978/note_taking_app_with_flutter', ('الكود على GitHub', 'Code on GitHub'))])

add('social-api', ('واجهة منصة التواصل الاجتماعي', 'Social media platform API'), ('منشورات ودردشة لحظية وإشعارات.', 'Posts, real-time chat and notifications.'),
    problem=('شبكة اجتماعية صغيرة تحتاج إشعارات ومحادثة لحظية دون أن ينتظر الطلب المهام البطيئة.', 'A small social network needs live notifications and chat without requests waiting on slow jobs.'),
    decisions=[('مهام البريد والإشعارات تبدأ بعد نجاح الحفظ (on_commit).', 'Email and notification tasks start after the commit (on_commit).'), ('قيد فريد يمنع تكرار المتابعة أو الحظر.', 'A unique constraint prevents duplicate follows and blocks.'), ('الحسابات غير المفعّلة تُحذف بمهمة يومية.', 'Accounts never activated are deleted by a daily task.')],
    built=[('مصادقة JWT و OAuth.', 'JWT and OAuth authentication.'), ('تخزين مؤقت بـ Redis ومهام Celery.', 'Redis caching and Celery tasks.'), ('WebSockets عبر Django Channels.', 'WebSockets with Django Channels.')],
    flows=[(('الطلب', 'Request'), [('العميل', 'Client'), ('Nginx', 'Nginx'), ('Gunicorn و Django', 'Gunicorn and Django'), ('PostgreSQL و Redis', 'PostgreSQL and Redis'), ('Celery', 'Celery')])],
    shots=[('social-locust-charts.png', ('اختبار تحمّل محلي ببيانات تجريبية: 30 مستخدماً متزامناً، 5210 طلبات دون أخطاء.', 'Local load test on demo data: 30 concurrent users, 5,210 requests, no failures.')),
           ('social-locust-stats.png', ('نتائج كل مسار: p95 يساوي 18 ms على جهاز محلي.', 'Per-endpoint results: 18 ms p95 on a local machine.')),
           ('social-prom-rate.png', ('Prometheus: معدّل الطلبات أثناء الاختبار.', 'Prometheus: request rate during the test.')),
           ('social-flower-tasks.png', ('مهام Celery في Flower.', 'Celery tasks in Flower.')),
           ('social-admin-posts.png', ('لوحة الإدارة ببيانات تجريبية.', 'Admin panel with demo data.')),
           ('social-api-swagger.png', ('صفحة Swagger', 'Swagger page'))], links=[('https://github.com/Motasem20007204978/Social_Media_API', ('الكود على GitHub', 'Code on GitHub'))])

add('drugstore', ('نظام إدارة صيدلية', 'Drug store management system'), ('مشروع التخرج 2024.', 'Graduation project, 2024.'),
    problem=('إدارة مخزون أدوية وطلبات صيدليات دون بيع كمية غير موجودة.', 'Manage drug stock and pharmacy orders without selling stock that does not exist.'),
    flows=[(('الطلب', 'Order'), [('العميل يطلب', 'Customer orders'), ('فحص المخزون', 'Stock check'), ('إشعار المدير', 'Staff notified'), ('الاعتماد', 'Approval')])],
    decisions=[('كل سطر في الطلب يُفحص مقابل المخزون، ويُعاد المخزون عند حذفه.', 'Each order line is checked against stock, and stock is restored if the line is deleted.'), ('حذف ناعم للأدوية حتى يبقى سجل الطلبات سليماً.', 'Drugs are soft-deleted so order history stays intact.'), ('الطلب المكتمل لا يُعدَّل.', 'A completed order cannot be changed.')],
    built=[('مخزون الأدوية والطلبات والمستخدمون.', 'Drug inventory, orders and users.'), ('صلاحيات للمدير والصيدلية.', 'Admin and pharmacy roles.'), ('إشعارات WebSocket و Swagger.', 'WebSocket notifications and Swagger.')],
    shots=[('drugstore-swagger.png', ('صفحة Swagger من تشغيل محلي', 'Swagger page from a local run')), ('drugstore-admin.png', ('تعديل دواء في لوحة الإدارة، ببيانات تجريبية', 'Editing a drug in the admin, demo data')),
           ('drugstore-er.png', ('مخطط قاعدة البيانات', 'Database diagram')), ('svc/02.jpg', ('مخطط قاعدة البيانات', 'Database diagram')), ('svc/16.jpg', ('دورة الطلب', 'Order flow')), ('svc/17.jpg', ('الصلاحيات', 'Permissions'))], links=[('https://github.com/Motasem20007204978/Drug_Store_MS_Project', ('الكود على GitHub', 'Code on GitHub'))])

add('scraping', ('مشاريع جمع البيانات', 'Data scraping projects'), ('استخراج وتنظيف وتخزين البيانات.', 'Extracting, cleaning and storing data.'),
    problem=('جمع عدد كبير من السجلات من مواقع وواجهات عامة في وقت معقول وبملف نظيف.', 'Collect many records from public sites and APIs in reasonable time, into a clean file.'),
    decisions=[('تنزيل الصفحات بعمليات متوازية.', 'Pages are fetched with parallel processes.'), ('تنظيف النصوص بالتعابير النمطية قبل الحفظ.', 'Text is cleaned with regular expressions before saving.'), ('معالجة الأخطاء وتسجيلها حتى يكمل التشغيل.', 'Errors are handled and logged so a run can finish.')],
    built=[('أكثر من 100,000 سجل من واجهات عامة.', 'Over 100,000 records from public APIs.'), ('multiprocessing قلّصت الزمن أكثر من 60%.', 'Multiprocessing cut run time by over 60%.'), ('استخراج وصفات وصور وتحويلها إلى PDF.', 'Recipe extraction, and images converted to PDF.')],
    flows=[(('خط العمل', 'Pipeline'), [('المواقع وواجهات API', 'Sites and APIs'), ('عمال متوازيون', 'Parallel workers'), ('تنظيف', 'Cleaning'), ('SQLite و JSON', 'SQLite and JSON')])],
    shots=[('scraping-output.jpg', ('عيّنة من البيانات', 'Sample output')), ('scraping-shops-illustrative.png', ('صورة توضيحية بصفوف مختلقة حسب مخطط السكربت', 'Illustrative: invented rows following the scraper schema')), ('scraping-games-illustrative.png', ('صورة توضيحية: حقول متطلبات الألعاب', 'Illustrative: game requirement fields')), ('svc/30.jpg', ('نتيجة من أحد السكربتات', 'Output of one script')), ('svc/31.jpg', ('من بيانات خام إلى جدول', 'From raw data to a table')), ('svc/32.jpg', ('من الكود', 'From the code'))])

STYLE = '''<style>.pj{max-width:900px;margin:0 auto;padding:32px 0 48px}.pj h2{font-size:24px;margin:36px 0 12px}.pj p,.pj li{color:#b6c7bd}
.steps{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:8px 0 18px}.step{background:#12201a;border:1px solid #2a4538;border-radius:12px;padding:10px 16px;font-size:15px}
.arr{color:#3ddc97}.bug{padding:14px 18px;margin-bottom:10px}.bug b{display:block;font-weight:600}.bug span{color:#9db0a5}
.shots{display:flex;flex-wrap:wrap;gap:16px;align-items:flex-start}.shots figure{margin:0;flex:1 1 220px}.shots img,.wide img{width:100%;height:auto;display:block}
.wide figure{margin:0 0 16px}figcaption{padding:10px 14px;color:#9db0a5;font-size:13px}</style>'''

def page(slug, d, i, shell):
    head, foot = shell
    t = lambda x: html.escape(x[i])
    arrow = '←' if i == 0 else '→'
    base = '../' if i == 0 else '../../'
    title = t(d['title'])
    b = [f'<main class="pj"><a href="../projects.html" style="color:#3ddc97">{t(T["back"])}</a><h1>{title}</h1><p>{t(d["intro"])}</p>']
    if 'links' in d:
        b.append('<div class="steps">' + ''.join(f'<a class="btn" style="border:1px solid #2a4538" href="{u}">{t(l)}</a>' for u, l in d['links']) + '</div>')
    if 'note' in d: b.append(f'<p><small>{t(d["note"])}</small></p>')
    if 'problem' in d: b.append(f'<h2>{t(T["problem"])}</h2><p>{t(d["problem"])}</p>')
    b.append(f'<h2>{t(T["built"])}</h2><ul>' + ''.join(f'<li>{t(x)}</li>' for x in d['built']) + '</ul>')
    fig = lambda f, c: f'<figure class="card"><img src="{base}assets/img/{f}" alt="{t(c)}" loading="lazy"><figcaption>{t(c)}</figcaption></figure>'
    if 'flows' in d or 'images' in d:
        b.append(f'<h2>{t(T["flow"])}</h2>')
        for name, steps in d.get('flows', []):
            b.append(f'<strong>{t(name)}</strong><div class="steps">' + f'<span class="arr">{arrow}</span>'.join(f'<span class="step">{t(s)}</span>' for s in steps) + '</div>')
        if 'images' in d: b.append('<div class="wide">' + ''.join(fig(*x) for x in d['images']) + '</div>')
    if 'bugs' in d:
        b.append(f'<h2>{t(T["bugs"])}</h2>' + ''.join(f'<div class="card bug"><b>{html.escape((a, e)[i])}</b><span>{t(T["fix"])}: {html.escape((f, g)[i])}</span></div>' for a, e, f, g in d['bugs']))
    if 'decisions' in d:
        b.append(f'<h2>{("قرارات في الكود", "Decisions in the code")[i]}</h2><ul>' + ''.join(f'<li>{t(x)}</li>' for x in d['decisions']) + '</ul>')
    if 'shots' in d:
        wide = any(f.startswith(('alghommaria', 'social', 'drugstore', 'scraping', 'rawdat', 'dawak', 'chmala', 'techcare', 'food', 'leads', 'svc/')) for f, _ in d['shots'])
        b.append(f'<h2>{t(T["shots"])}</h2><div class="{"wide" if wide else "shots"}">' + ''.join(fig(*x) for x in d['shots']) + '</div>')
    b.append('</main>')
    url = f'{SITE}/{"" if i == 0 else "en/"}projects/{slug}.html'
    h = head
    h = re.sub(r'<title>.*?</title>', f'<title>{title} | Motasem Al-Mobayyed</title>', h)
    h = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + t(d['intro']), h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + title, h)
    h = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\n', '', h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h)
    alt = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}/{p}projects/{slug}.html">\n' for l, p in (('ar', ''), ('en', 'en/'), ('x-default', '')))
    h = h.replace('</head>', f'<link rel="canonical" href="{url}">\n{alt}{STYLE}\n</head>')
    other = f'../en/projects/{slug}.html' if i == 0 else f'../../projects/{slug}.html'
    h = re.sub(r'href="[^"]*" hreflang="(en|ar)"( style="color:#9db0a5)', lambda m: f'href="{other}" hreflang="{m.group(1)}"{m.group(2)}', h)
    fix = lambda s: re.sub(r'(href|src)="(?!https?:|#|data:|mailto:|\.\./\.\./projects/|\.\./en/projects/)([^"]+)"', r'\1="../\2"', s)
    return fix(h) + ''.join(b) + fix(foot)

def main():
    for i, sub in enumerate(('', 'en')):
        src = open(os.path.join(ROOT, sub, 'projects.html'), encoding='utf-8').read()
        head = src[:src.index('<!--top-->')]
        foot = src[src.index('<!--/list-->') + len('<!--/list-->'):]
        foot = re.sub(r'<script>\s*\(function\(\)\{\s*var map=.*?</script>', '', foot, flags=re.S)
        os.makedirs(os.path.join(ROOT, sub, 'projects'), exist_ok=True)
        for slug, d in P.items():
            open(os.path.join(ROOT, sub, 'projects', slug + '.html'), 'w', encoding='utf-8').write(page(slug, d, i, (head, foot)))
    sm = os.path.join(ROOT, 'sitemap.xml')
    s = open(sm, encoding='utf-8').read()
    s = re.sub(r'<url><loc>[^<]*/projects/[^<]*</loc></url>\n', '', s)
    s = s.replace('</urlset>', ''.join(f'<url><loc>{SITE}/{p}projects/{k}.html</loc></url>\n' for p in ('', 'en/') for k in P) + '</urlset>')
    open(sm, 'w', encoding='utf-8').write(s)
    print(len(P), 'projects')

if __name__ == '__main__':
    main()
