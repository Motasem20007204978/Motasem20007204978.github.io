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
 ('مشروع التخرج 2023', 'Graduation project 2023'),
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
