# -*- coding: utf-8 -*-
"""سياسة خصوصية تطبيق جسر — iegy.net/jisr-privacy"""

SECTIONS = [
 ("الخلاصة", "<p>جسر مفيهوش حسابات ولا سيرفرات ولا إعلانات ولا أدوات تتبّع. الملفات بتنتقل مباشرة من جهازك لجهاز الطرف التاني، ومبتعدّيش على أي سيرفر تابع لنا.</p>"),
 ("اللي بنعرفه عنك", "<p>مفيش حاجة. مبنجمعش اسمك ولا بريدك ولا رقم تليفونك ولا موقعك، ومعندناش قاعدة بيانات أصلًا.</p>"),
 ("اللي بيتخزّن على جهازك", "<ul><li>اسم جهازك اللي بيظهر للي بتبعتله، وإعداداتك.</li><li>سجل النقل (أسماء الملفات والأجهزة والتاريخ) على جهازك بس، وتقدر تمسحه في أي وقت.</li><li>الأجهزة الموثوقة: مفتاح عام لكل جهاز وثقت فيه.</li><li>سجل تشخيص صغير (ما فيهوش أسماء ملفات)، بيفضل على جهازك ومبيتبعتش لأي حد غير لما تدوس «تقرير مشكلة» وتختار بنفسك تبعته لمين.</li></ul>"),
 ("الملفات وأثناء النقل", "<p>النقل بيتم مباشرة بين الجهازين على نفس الشبكة أو على واي فاي خاص بيتعمل من التطبيق أو Wi‑Fi Direct. الاتصال مشفّر ومتأكَّد منه بسر مشترك في الـQR، فمفيش حد تالت يقدر يقراه. الملفات المستلمة بتتحفظ في مكان على جهازك وبس.</p>"),
 ("الأذونات وليه محتاجينها", "<ul><li><b>الكاميرا:</b> لقراءة QR.</li><li><b>الصور والفيديو والملفات:</b> لاختيار اللي هتبعته.</li><li><b>جهات الاتصال:</b> لو اخترت تبعت جهة اتصال.</li><li><b>الأجهزة القريبة / الموقع:</b> أندرويد بيطلبه لإنشاء الواي فاي الخاص أو Wi‑Fi Direct أو الانضمام ليه. جسر مبيقراش موقعك.</li><li><b>الإشعارات:</b> لإظهار تقدم النقل.</li><li><b>قائمة التطبيقات:</b> لو عايز تبعت تطبيق مثبّت.</li><li><b>تثبيت الحزم:</b> لتثبيت تحديث التطبيق لما توافق عليه.</li></ul>"),
 ("الاتصال بالإنترنت", "<p>الاتصال الوحيد من التطبيق بالإنترنت هو التحقق من وجود تحديث، بقراءة ملف صغير من GitHub (iegy/Jisr). GitHub بيشوف عنوان الـIP زي أي موقع، وتقدر توقف التحقق من الإعدادات.</p>"),
 ("نسخة ويندوز ونسخة متجر مايكروسوفت", "<ul><li>كل اللي البرنامج بيحفظه (الإعدادات والأجهزة الموثوقة وسجل النقل وسجل التشخيص) بيفضل في فولدر واحد على جهازك، والملفات المستلمة بتتحفظ في الفولدر اللي تختاره (Downloads\\Jisr افتراضيًا).</li><li>الملفات اللي بتوصل بتتعلّم إنها جاية من جهاز تاني، زي أي ملف بيتحمّل من النت، عشان ويندوز يحذّرك قبل ما تشغّل برنامج منها.</li><li>البرنامج بيطلب السماح بالاتصال على الشبكات الخاصة بس (زي شبكة البيت)، عشان الأجهزة القريبة تلاقيه وتبعتله.</li><li>نسخة متجر مايكروسوفت مبتتصلش بالإنترنت خالص، وتحديثاتها بتيجي من المتجر نفسه. نسخة الموقع بتتحقق من وجود تحديث زي ما مكتوب فوق.</li></ul>"),
 ("غرفة الويب", "<p>لما تشغّل غرفة الويب، بتتفتح صفحة على جهازك بس، تدخلها من متصفح جهاز تاني على نفس الشبكة، وبتتقفل بعد وقت قصير أو لما توقفها. تقدر تحطّ عليها PIN.</p>"),
 ("الأطفال", "<p>جسر مش موجّه لأطفال معيّنين ومبيجمعش بيانات عن أي حد.</p>"),
 ("التغييرات والتواصل", "<p>لو اتغيّرت السياسة هنحدّث الصفحة دي ونغيّر التاريخ. أي سؤال: <a href=\"contact.html\">صفحة التواصل</a>.</p>"),
]

EN_SECTIONS = [
 ("Summary", "<p>Jisr has no accounts, no servers, no ads and no tracking. Files go straight from your device to the other person's device and never pass through any server of ours.</p>"),
 ("What we collect", "<p>Nothing. We do not collect your name, email, phone number or location, and we have no database.</p>"),
 ("What stays on your device", "<ul><li>Your device name, shown to the people you send to, and your settings.</li><li>Your transfer history (file names, device names, dates), which you can clear at any time.</li><li>Trusted devices: one public key for each device you chose to trust.</li><li>A small diagnostic log without file names. It never leaves your device unless you tap \u201cReport a problem\u201d and choose where to send it.</li></ul>"),
 ("Transfers", "<p>Files move directly between the two devices over the same local network, a private Wi\u2011Fi hotspot made by the app, or Wi\u2011Fi Direct. The connection is encrypted and verified with a shared secret in the QR code, so no third party can read it. Received files are saved only on your device.</p>"),
 ("Permissions (Android)", "<ul><li><b>Camera:</b> to scan QR codes.</li><li><b>Photos, videos and files:</b> to pick what you send.</li><li><b>Contacts:</b> only if you choose to send a contact.</li><li><b>Nearby devices / location:</b> Android requires it to create or join the private hotspot or Wi\u2011Fi Direct. Jisr does not read your location.</li><li><b>Notifications:</b> to show transfer progress.</li><li><b>Installed apps:</b> only if you choose to send an installed app.</li><li><b>Install packages:</b> to install an app update after you approve it.</li></ul>"),
 ("Windows and the Microsoft Store edition", "<ul><li>Everything the app keeps (settings, trusted devices, history, diagnostic log) stays in one folder on your PC. Received files are saved to the folder you choose (Downloads\\Jisr by default).</li><li>Received files are marked as coming from another device, like any download, so Windows warns you before running a program from them.</li><li>The app asks to accept connections on private networks only (such as your home network), so nearby devices can find it.</li><li>The Microsoft Store edition makes no internet connections at all; its updates come from the Store.</li></ul>"),
 ("Internet", "<p>The only internet connection the Android app and the website edition for Windows make is an update check that reads a small file from GitHub (iegy/Jisr). GitHub sees your IP address as any website would, and you can turn the check off in settings.</p>"),
 ("Web room", "<p>When you start the web room, a page opens on your own device only. Another device on the same network opens it in a browser, and it closes after a short time or when you stop it. You can protect it with a PIN.</p>"),
 ("Children", "<p>Jisr is not directed at children and collects no data about anyone.</p>"),
 ("Changes and contact", "<p>If this policy changes, we will update this page and its date. Questions: <a href=\"contact.html\">contact page</a>.</p>"),
]

def page():
    s = "".join(f'<section style="margin-top:30px"><h2 style="font-size:1.35rem">{t}</h2><div class="prose">{b}</div></section>' for t, b in SECTIONS)
    en = "".join(f'<section style="margin-top:30px"><h2 style="font-size:1.35rem">{t}</h2><div class="prose">{b}</div></section>' for t, b in EN_SECTIONS)
    EN = f'<div lang="en" dir="ltr" id="en" style="margin-top:60px;padding-top:30px;border-top:1px solid currentColor;text-align:left"><div class="eyebrow">PRIVACY · JISR</div><h2 style="font-size:clamp(1.6rem,4vw,2.2rem)">Jisr privacy policy</h2><p class="lead" style="margin-top:14px">Last updated: December 2026</p>{en}</div>'
    return f"""<section style="padding-block:clamp(60px,9vw,110px)"><div class="wrap" style="max-width:760px">
<div class="eyebrow">PRIVACY · جسر</div>
<h1 style="font-size:clamp(2rem,5vw,3rem)">سياسة الخصوصية — جسر</h1>
<p class="lead" style="margin-top:14px">آخر تحديث: ديسمبر 2026 · <a href="#en">English</a></p>{s}
{EN}
<p style="margin-top:40px"><a class="link-out" href="jisr.html">← رجوع لصفحة جسر</a></p></div></section>"""
