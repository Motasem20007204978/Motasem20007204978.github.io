"""Build the English edition (en/) from the Arabic pages.

Run from the repo root:  python3 tools/make_en.py
Arabic is the source. tools/en_pairs.json holds (Arabic, English) string pairs, replaced longest
first; the script then flips direction, fonts and paths, and prints any Arabic left over.
"""
import json, re, os, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://motasem20007204978.github.io'
PAGES = ['index', 'projects', 'services', 'about', 'contact']
N = 'معتصم المبيّض'
EXTRA = [
    ('<option>تجهيز مشروع مبني بالذكاء الاصطناعي</option>', '<option>Harden an AI-built project</option>'),
    ('<option>مراقبة وتنبيهات</option>', '<option>Monitoring and alerts</option>'),
    ('تجهيز مشروع مبني بأدوات الذكاء الاصطناعي للإنتاج', 'Making an AI-built project production-ready'),
    ('تجهيز مشروعك المبني بالذكاء الاصطناعي للإنتاج', 'Harden your AI-built project'),
    ('أراجع كود مشروعك كمهندس برمجيات وأصلح المهم: الأمان والأداء والاعتمادية. الأنسب لمشاريع Python وDjango.', 'I review your code as a software engineer and fix what matters: security, performance and reliability. Best fit: Python and Django projects.'),
    ('تقرير بالمشاكل مرتّبة حسب الخطورة', 'A report of the problems ranked by risk'),
    ('إصلاح أهم خمس مشاكل: الصلاحيات والأسرار والتحقق من المدخلات والاستعلامات البطيئة والتخزين المؤقت', 'Fixes for the top five: permissions, secrets, input validation, slow queries and caching'),
    ('قياسات قبل الإصلاح وبعده، وملاحظة على كل تغيير', 'Before-and-after measurements, with a note on every change'),
    ('أستخدم أدوات الذكاء الاصطناعي في عملي وأراجع كل مخرجاتها، وفي منصة المدرسة حددت بنفسي التخزين المؤقت والأقفال والفهارس', 'I use AI coding tools and review every output; on the school platform I specified the caching, locks and indexes myself'),
    ('مراقبة وتنبيهات للنظام الخلفي', 'Monitoring and alerts for a backend'),
    ('مراقبة وتنبيهات لنظامك الخلفي', 'Monitoring and alerts for your backend'),
    ('اعرف بالمشكلة قبل أن يخبرك عملاؤك: مراقبة وتنبيهات لنظامك بـ Docker.', 'Know about a problem before your customers tell you: monitoring and alerts for your backend with Docker.'),
    ('مقاييس Prometheus للتطبيق والسيرفر: الطلبات والأخطاء وزمن الاستجابة', 'Prometheus metrics for app and server: requests, errors and response time'),
    ('لوحة Grafana بأهم الأرقام', 'A Grafana dashboard with the key numbers'),
    ('حتى خمس قواعد تنبيه تصل إلى Telegram أو Slack', 'Up to five alert rules sent to Telegram or Slack'),
    ('إعداد Docker Compose مع شرح مكتوب', 'A Docker Compose setup with written notes'),
    ('ركّبت مراقبة Prometheus وGrafana لدواك، وأضفت Prometheus وAlertmanager وJaeger وLoki لنظام توصيل طعام', 'I set up Prometheus and Grafana on Dawak, and added Prometheus, Alertmanager, Jaeger and Loki to a food delivery system'),
    ('<img class="zoom" src="assets/img/svc/25.jpg"', '<img class="zoom" src="assets/img/service-bot-en.png"'),
    ('<img class="zoom" src="assets/img/svc/05.jpg"', '<img class="zoom" src="assets/img/service-deploy-en.png"'),
    ('service-bot-ar.png', 'service-bot-en.png'),
    ('alt="رسم توضيحي لبوت بأزرار"', 'alt="Illustration of a button bot"'),
    ('service-mcp-ar.png', 'service-mcp-en.png'),
    ('alt="رسم توضيحي لخادم MCP بموافقة المسؤول"', 'alt="Illustration of an MCP server with admin approval"'),
    ('service-flows-ar.png', 'service-flows-en.png'),
    ('alt="رسم توضيحي لنموذج داخل المحادثة"', 'alt="Illustration of a form inside a chat"'),
    ('service-deploy-ar.png', 'service-deploy-en.png'),
    ('alt="رسم توضيحي لنشر Django"', 'alt="Illustration of a Django deployment"'),
    ('alt="توثيق Swagger لنظام توصيل الطعام"', 'alt="Swagger docs of the food delivery system"'),
    ('alt="صورة توضيحية لمخرجات سكربت جمع البيانات"', 'alt="Illustrative scraper output"'),
    ('alt="لوحة تحكم منصة المدرسة"', 'alt="Admin dashboard of the school platform"'),
    ('alt="لوحة نظام العملاء المحتملين، ببيانات وهمية"', 'alt="Leads system admin, fictional data"'),
    ('alt="شاشة تطبيق الأذكار"', 'alt="Azkar app screen"'),
    ('مشاريع العملاء تُعرض على مستوى المعمارية فقط.', 'Client projects are shown at architecture level only.'),
    ('التفاصيل والصور', 'Details and images'),
    ('اختر مشروعاً لترى التفاصيل وسير العمل والصور.', 'Pick a project to see its details, workflow and images.'),
    ('صفحة Swagger لواجهة منصة التواصل', 'Swagger page of the social platform API'),
    ('مخطط قاعدة بيانات نظام الصيدلية', 'Database diagram of the pharmacy system'),
    ('عيّنة من البيانات المستخرجة في جدول', 'Sample of the extracted data in a table'),
    ('بحث دواك عن الأدوية', 'Dawak medicine search'),
    ('شاشة اختيار اللغة في Chmala', 'Chmala language screen'),
    ('الصفحة الرئيسية لـ TechCare', 'TechCare home page'),
    ('وتنبيه داخل التطبيق بالإصدارات الجديدة', 'and an in-app notice for new versions'),
    ('الصفحة الرئيسية، من نسخة محلية. صورة الأقصى: Godot13، ويكيميديا كومنز، CC BY-SA 4.0.', 'Homepage, from a local copy. Al-Aqsa photo: Godot13, Wikimedia Commons, CC BY-SA 4.0.'),
    ('الصفحة الرئيسية لمنصة المدرسة الغمارية', 'Homepage of the Algommaryya School platform'),
    ('رسم يقارن زمن استعلام الألبومات قبل التحسين وبعده', 'Chart of the album query time before and after the fix'),
    ('استعلام الألبومات من 130 ms إلى أقل من 1 ms، على بيانات مولّدة محليًا.', 'Album query cut from 130 ms to under 1 ms, on locally generated data.'),
    (">بعيد</a>", ">Baaeed</a>"),
    ("اختبار تحمّل بـ Locust و Claude Code على نسخة محلية بنواتين وبيانات مولّدة: 100 زائر متزامن، p95 يساوي 91 ms، بدون أخطاء.",
     "Load-tested a local 2-core copy on generated data with Locust and Claude Code: 100 simultaneous visitors at a 91 ms p95 with no errors."),
 ('مهندس برمجيات متخصص في أنظمة الـBackend وربطها بالذكاء الاصطناعي. أصمّم الواجهات وقواعد البيانات والتخزين المؤقت والمصادقة، وأنشر وأراقب ما أبنيه. Python وDjango أقوى أدواتي، وأنتقل بين التقنيات بالأساسيات، كما في تطبيق Flutter الذي أبنيه الآن. أستخدم أدوات الذكاء الاصطناعي في البرمجة وأراجع كل مخرجاتها بنفسي، وأتعلّم حاليًا هندسة الذكاء الاصطناعي: أساسيات تعلّم الآلة والنماذج، وRAG، والبحث الدلالي، وتقييم مخرجات النماذج.', "Software engineer focused on backend systems and AI integrations. I design APIs, databases, caching and authentication, then deploy and monitor what I build. Python and Django are my strongest tools, and I move between stacks on engineering fundamentals, as with the Flutter app I'm building now. I use AI coding tools and review every output myself, and I'm currently learning AI engineering: machine learning and model fundamentals, RAG, semantic search, and evaluating model output."),
 ('<li>مطوّر وحيد لمنصة مدرسية عربية، من النموذج الأولي إلى نشر حي على Docker وNginx وCloudflare وCoolify</li>', '<li>Sole developer of an Arabic school platform, from prototype to live deployment on Docker, Nginx, Cloudflare and Coolify</li>'),
 ('خادم MCP يقترح فيه وكلاء الذكاء الاصطناعي المحتوى، ولا يُنشر شيء دون موافقة المسؤول', "An MCP server where AI agents propose content, and nothing goes live without an admin's approval"),
 ('قفل تفاؤلي يمنع المحررين من الكتابة فوق تعديلات بعضهم، ورفع مباشر إلى S3 لملفات حتى 2 GB', "Optimistic locking so editors can't overwrite each other's changes, and direct-to-S3 uploads for files up to 2 GB"),
 ('تطبيقا أندرويد بـ Flet: مركز قرآن يعمل دون إنترنت ويزامن SQLite مع PostgreSQL، وتطبيق أذكار', 'Two Flet Android apps: a Quran center app that works offline and syncs SQLite with PostgreSQL, and an azkar app'),
 ('تطبيق روضات المتون بـ Flutter (قيد التطوير): يعمل دون إنترنت مع تحديثات محتوى موقّعة', 'Rawdat Al-Mutoon Flutter app (in development): works offline, with signed content updates'),
 ('البنية: Docker Compose وWebSockets وS3 وتقوية CI، ونشر على Fly.io وCoolify', 'Infrastructure: Docker Compose, WebSockets, S3 and CI hardening, deployed on Fly.io and Coolify'),
 ('نظام مراقبة ركّبته بنفسي: تتبّع بـOpenTelemetry (Jaeger) ومقاييس Prometheus ولوحات Grafana وقواعد تنبيه، استخدمته لتتبّع الطلبات وسير العمل الفاشلة حتى سببها', 'Observability I set up myself: OpenTelemetry tracing (Jaeger), Prometheus metrics, and Grafana dashboards and alert rules, used to trace failed requests and workflows to their cause'),
 ('سوق بيانات عملاء محتملين بنيته من الصفر: توزيع تلقائي بالتناوب (round robin) يراعي رصيد كل عميل وحدّه اليومي ويمنع بيع نفس الـlead مرتين', "Leads marketplace built from scratch: automatic round-robin lead distribution that respects each customer's balance and daily cap and never sells the same lead twice"),
 ('فحص جودة تلقائي في طوابير Celery حسب الأولوية: التكرار خلال 24 ساعة، الإيميل والهاتف، كشف الـVPN، ومطابقة دولة الـIP مع دولة الهاتف، مع تسعير لكل عميل واسترجاع الرصيد', 'Automated lead quality checks in prioritized Celery queues: 24-hour duplicates, email and phone, VPN detection, and IP-to-phone country matching, with per-customer pricing and refunds'),
 ('نظام توصيل طعام بنيته من الصفر: مطاعم وعملاء وسائقون، محافظ، مصادقة OTP بالرسائل، وتسعير بعمولات ورسوم فيزا وماستركارد ومدى', 'Food delivery system built from scratch: restaurants, customers and drivers, wallets, SMS OTP auth, and pricing with commissions and Visa, Mastercard and mada fees'),
 ('نفس النظام: محادثات وإشعارات لحظية بـ WebSockets ومهام Celery وRedis، وأضفت لاحقًا (2026) من عندي مراقبة بـ Prometheus وAlertmanager وJaeger، مع تنبيهات Slack بثلاث درجات خطورة (p95 وتعطّل الخدمات وارتفاع الطلبات)، وجرّبتها على سيرفر', 'Same system: real-time chats and notifications over WebSockets, Celery and Redis jobs; later (2026) I added Prometheus, Alertmanager and Jaeger monitoring on my own, with three-level Slack alerts (p95 latency, failing services, traffic spikes), and tested it on a server'),
 ('سوق لبيانات العملاء المحتملين: توزيع تلقائي بالتناوب (round robin) يراعي رصيد العميل وحدّه اليومي، فحص جودة تلقائي (التكرار، الـVPN، تطابق دولة الـIP مع رقم الهاتف)، فلترة حسب المجال والدولة والسعر، مصادقة OTP، لوحتا عميل وموظفين، إشعارات لحظية وإيصالات. دوري: مهندس Backend.', 'Leads data marketplace: round-robin lead distribution with balance and daily caps, automated lead quality checks (duplicates, VPN IPs, IP-to-phone country match), filtering by field, country and price, OTP auth, customer and staff panels, real-time notifications and receipts. My role: backend engineer.'),
 ('مطاعم وعملاء وتوصيل: قوائم وطلبات ومحافظ ودفع، مصادقة OTP بالرسائل، محادثات وإشعارات لحظية، وأضفت لاحقًا من عندي مراقبة بـ Prometheus وAlertmanager وJaeger، مع تنبيهات Slack حسب الخطورة. دوري: مهندس Backend.', 'Restaurants, customers and deliveries: menus, orders, wallets and payments, SMS OTP auth, real-time chats and notifications, with Prometheus, Alertmanager and Jaeger monitoring and severity-based Slack alerts I added later on my own. My role: backend engineer.'),
 ('مهندس برمجيات متخصص في الـBackend وتكامل الذكاء الاصطناعي بـ Python و Django: واجهات REST، تطبيقات أندرويد تعمل دون إنترنت، وذكاء اصطناعي بموافقة بشرية.', 'Software engineer focused on backend systems and AI integrations with Python and Django: REST APIs, offline-first Android apps, and AI with human approval.'),
 ('مهندس برمجيات · Backend وتكامل الذكاء الاصطناعي · Python و Django', 'Software Engineer · Backend & AI Integrations · Python & Django'),
 ('خبرة فعلية: ', 'Done before: '),
 ('بنيت واجهات دواك وChmala، وسوق الـLeads، ونظام توصيل الطعام', 'Built the APIs for Dawak and Chmala, the leads marketplace and the food delivery system'),
 ('استخرجت أكثر من 100,000 سجل لمنصة معروف، وكشطت وصفات أطياب طبخة لـTechCare', 'Extracted 100,000+ records from Maroof, and scraped Atyab Tabkha recipes for TechCare'),
 ('طوّرت بوت رفع ألبومات لمنصة المدرسة بـ aiogram وبمساعدة Claude Code', 'Built a photo-album upload bot for the school platform with aiogram and Claude Code'),
 ('منصة المدرسة الغمارية: موقع عربي بلوحة تحرير، بحث عربي، ورفع ملفات حتى 2 GB', 'Algommaryya School platform: Arabic site with an editing panel, Arabic search and uploads up to 2 GB'),
 ('سوق الـLeads: لوحتا عميل وموظفين، أرصدة ومعاملات، وصلاحيات حسب الدور', 'Leads marketplace: customer and staff panels, balances and transactions, and role-based permissions'),
 ('خادم MCP لمنصة المدرسة بموافقة المسؤول، وتحقق الأدوية بالذكاء الاصطناعي في دواك', 'An MCP server for the school platform with admin approval, and AI medicine validation at Dawak'),
 ('دواك: Flows وقوالب وOTP عبر Meta Cloud API مع تحقق HMAC من الـwebhooks', 'Dawak: Flows, templates and OTP over the Meta Cloud API with HMAC-verified webhooks'),
 ('تطبيق مركز القرآن (مزامنة SQLite مع PostgreSQL) وتطبيق الأذكار', 'The Quran center app (SQLite to PostgreSQL sync) and the azkar app'),
 ('اختياري: مراقبة وتنبيهات بـ Prometheus وGrafana', 'Optional: Prometheus and Grafana monitoring and alerts'),
 ('نشرت منصة المدرسة على Coolify وCloudflare، وركّبت مراقبة Prometheus وGrafana لدواك', 'Deployed the school platform on Coolify and Cloudflare, and set up Prometheus and Grafana monitoring for Dawak'),
 # experience (MOHAMMED TARFA LIMITED, TechCare) and client projects
 ('البحث عن الأدوية وتوزيع الطلبات على الصيدليات بإرسال متتالي (Django وDRF وCelery وRedis)', 'Medicine search and order distribution with sequential pharmacy dispatch (Django, DRF, Celery, Redis)'),
 ('خوارزميات ترتيب الصيدليات وإيقاف غير النشطة: تقييم صحة، مستويات، تخصص ومسافة، وحد يومي حسب المنطقة الزمنية', 'Pharmacy ranking and inactivation algorithms: health scoring, tiers, specialty and distance, and timezone-aware daily caps'),
 ('تكامل WhatsApp Cloud API (قوالب وFlows وOTP) مع تحقق HMAC من الـ webhooks', 'WhatsApp Cloud API integration (templates, Flows, OTP) with HMAC-verified webhooks'),
 ('محرك إعلانات حسب نية البحث باستهداف جغرافي وفوترة غير متزامنة وبوت واتساب للمعلنين', 'Intent-based ads engine with geo targeting, async billing and a WhatsApp bot for advertisers'),
 ('تحقق وتصنيف للأدوية بالذكاء الاصطناعي، وجسر مزامنة مؤمَّن بـ HMAC بين دواك وChmala', 'AI medicine validation and classification, and an HMAC-secured sync bridge between Dawak and Chmala'),
 ('Chmala: مصادقة OTP وJWT، وبحث trigram في PostgreSQL بفهارس GIN', 'Chmala: OTP and JWT authentication, and PostgreSQL trigram search with GIN indexes'),
 ('البنية: Docker Compose وWebSockets وS3 ومراقبة وتقوية CI، ونشر على Fly.io وCoolify', 'Infrastructure: Docker Compose, WebSockets, S3, observability and CI hardening, deployed on Fly.io and Coolify'),
 ('مهندس Backend</h3>', 'Backend Engineer</h3>'),
 ('style="color:#3ddc97">دواك</a> و<a', 'style="color:#3ddc97">Dawak</a> and <a'),
 ('مطوّر Full-Stack', 'Full-Stack Developer'),
 (' · منصة صحية', ' · health platform'),
 ('إعادة هيكلة منصة Django وWagtail قائمة لتسهيل الصيانة', 'Restructured an existing Django and Wagtail platform for maintainability'),
 ('واجهة لتحليل الوجبات بالذكاء الاصطناعي: صورة الوجبة ← المكونات والقيم الغذائية ونصائح لمرضى السكري (Gemini)', 'AI meal analyzer API: meal photo → ingredients, nutrition values and diabetes advice (Gemini)'),
 ('تحسين الواجهة الأمامية وتطبيق توصيات تقرير SEO، وتحسين المدونة وحاسبة عمر القلب', 'Improved the frontend, applied an SEO report, and optimized the blog and heart-age calculator'),
 (' · مشروع التخرج: نظام إدارة صيدلية', ' · Graduation project: drug store management system'),
 ('مشروع التخرج 2024', 'Graduation project 2024'),
 ('خبرة عمل', 'Work experience'),
 ('منصة Chmala', 'Chmala platform'),
 ('منصة TechCare', 'TechCare platform'),
 ('نظام للصيادلة متزامن مع دواك: مصادقة OTP وJWT، بحث trigram بفهارس GIN، ومزامنة أحداث عبر Celery.', 'System for pharmacists synced with Dawak: OTP and JWT auth, trigram search with GIN indexes, and Celery event sync.'),
 ('منصة صحية بـ Django وWagtail: إعادة هيكلة، تحليل صور الوجبات بالذكاء الاصطناعي، وتحسين الواجهة وSEO.', 'Django and Wagtail health platform: restructuring, AI meal-photo analysis, and frontend and SEO improvements.'),
 ('نظام إدارة العملاء المحتملين', 'Leads management system'),
 ('سوق لبيانات العملاء المحتملين: فلترة حسب المجال والدولة والسعر، مصادقة OTP، لوحتا عميل وموظفين، إشعارات لحظية وإيصالات. دوري: مهندس Backend ومصمّم النظام.', 'Leads data marketplace: filtering by field, country and price, OTP auth, customer and staff panels, real-time notifications and receipts. My role: backend engineer and system architect.'),
 ('مطاعم وعملاء وتوصيل: قوائم وطلبات ومحافظ ودفع، مصادقة OTP بالرسائل، محادثات وإشعارات لحظية، ومراقبة بـ Prometheus وJaeger. دوري: مهندس Backend ومصمّم النظام.', 'Restaurants, customers and deliveries: menus, orders, wallets and payments, SMS OTP auth, real-time chats and notifications, and monitoring with Prometheus and Jaeger. My role: backend engineer and system architect.'),
 ('واجهة REST لشركات B2B: مصادقة OTP وصلاحيات، ودورة حياة العملاء المحتملين وتوزيعهم وإشعاراتهم. دوري: مهندس Backend ومصمّم النظام.', 'B2B REST API: OTP auth and roles, lead lifecycle, allocation and notifications. My role: backend engineer and system architect.'),
 ('نظام توصيل الطعام', 'Food delivery system'),
 ('واجهات للطلبات والدفع وإدارة المطاعم بصلاحيات متعددة ومصادقة OTP. دوري: مهندس Backend ومصمّم النظام.', 'APIs for orders, payments and restaurant management with multi-role access and OTP auth. My role: backend engineer and system architect.'),
 ('نظام توصيل طعام: واجهات للمطاعم والعملاء والتوصيل (قوائم وطلبات وأوقات عمل ومحافظ)، مصادقة OTP بالرسائل وخدمة دفع', 'Food delivery system: APIs for restaurants, customers and deliveries (menus, orders, working hours, wallets), SMS OTP auth and a payment service'),
 ('نفس النظام: محادثات وإشعارات لحظية بـ WebSockets، مهام Celery وRedis، ومراقبة بـ Prometheus وJaeger', 'Same system: real-time chats and notifications over WebSockets, Celery and Redis jobs, and monitoring with Prometheus and Jaeger'),
 ('سوق بيانات عملاء محتملين: فلترة حسب المجال والدولة والسعر، مصادقة OTP، لوحتا عميل وموظفين، وإشعارات لحظية', 'Leads marketplace: filtering by field, country and price, OTP auth, customer and staff panels, and real-time notifications'),
 ('تحليل متطلبات العملاء عن بُعد وتقدير النطاق والاتفاق على خطة التسليم', 'Analyzed remote clients\' requirements, estimated scope and agreed delivery plans'),
 ('مهندس Backend ومصمّم أنظمة', 'Backend Engineer & System Architect'),
 ('عمل حر: مشاريع لعملاء', 'Freelance: client projects'),
 ('أداة لجمع الوصفات من موقع أطيب طبخة (Selenium وBeautifulSoup) باستخراج متوازٍ عبر multiprocessing وتصدير JSON', 'Recipe scraper for Atyab Tabkha (Selenium, BeautifulSoup) with parallel extraction via multiprocessing and JSON export'),
 ('عملت على:', 'Worked on:'),
 ('ومشاريع لعملاء على خمسات ومستقل', 'and client projects on Khamsat and Mostaql'),
 # reviews marquee
 ('آراء العملاء', 'Client reviews'),
 ('كل التقييمات على خمسات ←', 'All reviews on Khamsat ←'),
 ('من 7 تقييمات على خمسات، منقولة كما كتبها أصحابها.', 'from 7 reviews on Khamsat, quoted in the original Arabic.'),
 ('لقطة من نظام مركز القرآن ببيانات تجريبية', 'Screenshot of the Quran center system with sample data'),
 ('تصميم مبدئي لتطبيق روضة المتون بنصوص تجريبية', 'Concept design for the Rawdat Al-Mutoon app with placeholder text'),
 ('صفحة Swagger لواجهة REST الخاصة بمنصة المدرسة الغمارية', 'Swagger page of the Algommaryya School platform REST API'),
 ('توثيق واجهة REST للمنصة (OpenAPI 3.0): قراءة عامة وكتابة للإدارة فقط.', 'REST API documentation for the platform (OpenAPI 3.0): public read, admin-only write.'),
 ('توثيق واجهة المنصة', 'Platform API documentation'),
 # titles and meta
 (f'الرئيسية | {N} · Motasem Al-Mobayyed', 'Home | Motasem Al-Mobayyed'),
 (f'المشاريع | {N} · Motasem Al-Mobayyed', 'Projects | Motasem Al-Mobayyed'),
 (f'الخدمات | {N} · Motasem Al-Mobayyed', 'Services | Motasem Al-Mobayyed'),
 (f'الخبرات والشهادات | {N} · Motasem Al-Mobayyed', 'Experience and certificates | Motasem Al-Mobayyed'),
 (f'تواصل | {N}', 'Contact | Motasem Al-Mobayyed'),
 ('الرئيسية | Motasem Al-Mobayyed', 'Home | Motasem Al-Mobayyed'),
 ('المشاريع | Motasem Al-Mobayyed', 'Projects | Motasem Al-Mobayyed'),
 ('الخدمات | Motasem Al-Mobayyed', 'Services | Motasem Al-Mobayyed'),
 ('الخبرات والشهادات | Motasem Al-Mobayyed', 'Experience and certificates | Motasem Al-Mobayyed'),
 (f'خبرات {N} وتعليمه وشهاداته ومهاراته.', 'Experience, education, certificates and skills of Motasem Al-Mobayyed.'),
 ('خدمات Backend وواجهات REST وتطبيقات أندرويد وتكامل الذكاء الاصطناعي والنشر والمراقبة.', 'Backend, REST API, Android app, AI integration, deployment and monitoring services.'),
 (f'مشاريع {N}: منصات حيّة وتطبيقات أندرويد وواجهات REST مع الصور والروابط.', 'Projects by Motasem Al-Mobayyed: live platforms, Android apps and REST APIs, with screenshots and links.'),
 ('مصمّم أنظمة ومهندس Backend بـ Python و Django: واجهات REST، تطبيقات أندرويد تعمل دون إنترنت، وذكاء اصطناعي بموافقة بشرية.', 'Systems designer and backend engineer in Python and Django: REST APIs, offline Android apps, and AI with human approval.'),
 # alt text
 ('لقطة من تطبيق الأذكار', 'Screenshot of the Azkar app'),
 ('لوحة تحكم منصة المدرسة الغمارية', 'Admin dashboard of the Al-Ghumari school platform'),
 ('معتصم المبيّض، مهندس برمجيات', 'Motasem Al-Mobayyed, software engineer'),
 ('شاشة قائمة الملاحظات (ملاحظات تجريبية)', 'Notes list screen (sample notes)'),
 ('شاشة تحرير ملاحظة (ملاحظات تجريبية)', 'Edit note screen (sample notes)'),
 ('اللقطات بملاحظات تجريبية.', 'Screenshots use sample notes.'),
 # contact form (mailto text)
 ('السلام عليكم،', 'Hello,'),
 ('الموعد المطلوب', 'Preferred timing'),
 ('"طلب: "', '"Request: "'),
]

def load_pairs():
    p = json.load(open(os.path.join(ROOT, 'tools', 'en_pairs.json'), encoding='utf-8'))
    p = [tuple(x) for x in p] + EXTRA
    return sorted(p, key=lambda x: -len(x[0]))

CTA = re.compile(r'(<a class="btn" href="[^"]*" style="background:#3ddc97;color:#06261a;padding:8px 20px">[^<]*</a>)')
SW = ('<div style="display:flex;gap:16px;align-items:center"><a href="@@LINK@@" hreflang="@@HL@@" '
      'style="color:#9db0a5;font-size:14px;border:1px solid #2a4538;border-radius:999px;padding:4px 12px">@@LBL@@</a>\\1</div>')

def alt_links(page):
    ar = f'{SITE}/' if page == 'index' else f'{SITE}/{page}.html'
    en = f'{SITE}/en/' if page == 'index' else f'{SITE}/en/{page}.html'
    return ar, en

def head_links(page, canonical):
    ar, en = alt_links(page)
    return (f'<link rel="canonical" href="{canonical}">\n'
            f'<link rel="alternate" hreflang="ar" href="{ar}">\n'
            f'<link rel="alternate" hreflang="en" href="{en}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{ar}">\n')

def main():
    pairs = load_pairs()
    os.makedirs(os.path.join(ROOT, 'en'), exist_ok=True)
    for n in PAGES:
        path = os.path.join(ROOT, f'{n}.html')
        s = open(path, encoding='utf-8').read()
        # strip a previous switch / head links so the script can be re-run
        s = re.sub(r'<div style="display:flex;gap:16px;align-items:center"><a href="[^"]*" hreflang="[^"]*"[^>]*>[^<]*</a>(<a class="btn"[^>]*>[^<]*</a>)</div>', r'\1', s)
        s = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\n', '', s)
        assert CTA.search(s), n
        base = CTA.sub(SW, s, count=1)
        ar_page = base.replace('@@LINK@@', f'en/{n}.html').replace('@@HL@@', 'en').replace('@@LBL@@', 'EN')
        ar_page = ar_page.replace('<meta property="og:type"', head_links(n, alt_links(n)[0]) + '<meta property="og:type"', 1)
        open(path, 'w', encoding='utf-8').write(ar_page)

        t = base
        # blocks marked data-keep (quoted client reviews) stay exactly as written
        kept = re.findall(r'<figure class="rv" data-keep.*?</figure>', t, flags=re.S)
        for i, k in enumerate(kept):
            t = t.replace(k, f'@@KEEP{i}@@', 1)
        for a, e in pairs:
            t = t.replace(a, e)
        for i, k in enumerate(kept):
            t = t.replace(f'@@KEEP{i}@@', k, 1)
        t = t.replace('@@LINK@@', f'../{n}.html').replace('@@HL@@', 'ar').replace('@@LBL@@', 'العربية')
        t = t.replace('lang="ar" dir="rtl"', 'lang="en" dir="ltr"')
        t = t.replace('IBM+Plex+Sans+Arabic', 'IBM+Plex+Sans').replace('"IBM Plex Sans Arabic"', '"IBM Plex Sans"')
        t = t.replace('padding:0 18px 0 0', 'padding:0 0 0 18px').replace('margin:0 0 6px 6px', 'margin:0 6px 6px 0')
        t = t.replace('src="assets/', 'src="../assets/').replace('href="assets/', 'href="../assets/')
        t = t.replace(f'content="{SITE}/', f'content="{SITE}/en/').replace(f'content="{SITE}/en/en/', f'content="{SITE}/en/')
        t = t.replace('<meta property="og:locale"', '<meta property="og:locale"')
        t = re.sub(r'<link rel="canonical"[^>]*>\n', '', t)
        t = re.sub(r'<link rel="alternate"[^>]*>\n', '', t)
        t = t.replace('<meta property="og:type"', head_links(n, alt_links(n)[1]) + '<meta property="og:type"', 1)
        t = re.sub(r'(\d+) ← (\d+)', r'\1 → \2', t)
        t = t.replace('justify-content:space-between;align-items:center;gap:8px;padding-top:12px;border-top', 'justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px 12px;padding-top:12px;border-top')
        t = t.replace('</style>', '.btn{white-space:nowrap}\n</style>', 1)
        t = t.replace(' ←<', ' →<')
        t = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + alt_links(n)[1] + m.group(2), t)
        left = sorted(set(re.findall(r'[\u0600-\u06FF]+', re.sub(r'<figure class="rv" data-keep.*?</figure>', '', t, flags=re.S))))
        open(os.path.join(ROOT, 'en', f'{n}.html'), 'w', encoding='utf-8').write(t)
        print(n, 'Arabic words left in EN:', left)

if __name__ == '__main__':
    main()
