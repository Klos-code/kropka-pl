#!/usr/bin/env python3
"""Builds the service page "Карта побуту в Катовіце" (UA) and its RU twin.

Style, cookie banner and consent loader are copied from the language's
homepage, so the page always matches the main site. Re-run after editing
the texts below:  python3 tools/pages/build_karta_pobytu.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SLUG = "karta-pobytu-katowice"
PHONE = "+48539408468"
PHONE_H = "+48 539 408 468"

URLS = {
    "ru": f"https://kropkapl.com/{SLUG}/",
    "uk": f"https://kropkapl.com/ua/{SLUG}/",
}

T = {
    "uk": {
        "home": "/ua/",
        "homepage_file": "ua/index.html",
        "out": f"ua/{SLUG}/index.html",
        "locale": "uk_UA",
        "title": "Карта побуту в Катовіце — документи, строки, супровід | Kropka.pl",
        "desc": "Карта побуту в Катовіце: хто може подати, які документи потрібні, як проходить подача через MOS і скільки чекати децизію в Śląski Urząd Wojewódzki. Тел. +48 539 408 468.",
        "nav": ["Послуги", "Як працюємо", "Про нас", "Контакти"],
        "nav_cta": "Залишити заявку",
        "crumbs": ["Головна", "Карта побуту в Катовіце"],
        "eyebrow": "Karta pobytu · Katowice",
        "h1": 'Карта побуту<br/><span class="accent">в Катовіце</span>',
        "lead": "Готуємо документи, подаємо заяву і супроводжуємо справу в Śląski Urząd Wojewódzki до отримання карти. Говоримо українською, російською, польською та англійською. Офіс у центрі Катовіце.",
        "btn_call": f"Зателефонувати {PHONE_H}",
        "btn_form": "Залишити заявку",
        "what_h": "Що таке карта побуту",
        "what_p": [
            "Карта побуту (karta pobytu) — документ, який підтверджує ваше право жити в Польщі. Найчастіше йдеться про дозвіл на тимчасове перебування (pobyt czasowy): його видають на строк до 3 років на конкретній підставі — робота, навчання, сім'я чи власна фірма.",
            "Після кількох років легального перебування можна думати про наступний крок: постійне перебування (pobyt stały) або карту резидента ЄС.",
        ],
        "grounds_h": "На якій підставі можна подати",
        "grounds": [
            ("Робота", "Pobyt czasowy i praca — найпоширеніша підстава. Потрібен роботодавець, який підтвердить умови працевлаштування."),
            ("Навчання", "Для студентів польських вишів: потрібне підтвердження навчання і засоби на проживання."),
            ("Сім'я", "Łączenie rodzin — для подружжя і дітей іноземця, який легально живе в Польщі, а також для подружжя громадян Польщі."),
            ("Власна фірма", "Для тих, хто веде бізнес у Польщі: JDG або sp. z o.o."),
            ("CUKR", "Окрема карта для громадян України зі статусом UKR. Підходить не всім — перевіримо вашу ситуацію."),
        ],
        "steps_h": "Як проходить процедура в Катовіце",
        "steps": [
            ("Розбір ситуації", "Перевіряємо підставу, строк вашого легального перебування і можливі ризики."),
            ("Документи", "Складаємо список під вашу підставу, перевіряємо кожен документ, за потреби зв'язуємося з роботодавцем."),
            ("Подача через MOS", "З 27 квітня 2026 року заява подається тільки електронно, через новий портал MOS. Подати її потрібно до закінчення вашого легального перебування."),
            ("Візит в urząd", "У Śląski Urząd Wojewódzki потрібно особисто здати відбитки пальців."),
            ("Очікування і wezwania", "Urząd може попросити додаткові документи (wezwanie). Відповісти треба в строк — ми стежимо за цим."),
            ("Децизія і карта", "Після позитивної децизії карту виготовляють, і ви отримуєте її в urzędzie."),
        ],
        "docs_h": "Які документи потрібні",
        "docs_intro": "Базовий набір. Точний список залежить від підстави — його ми складаємо під вашу ситуацію.",
        "docs": [
            "Паспорт",
            "Фотографія",
            "Заява (wniosek) у системі MOS",
            "Документ-підстава: від роботодавця (załącznik nr 1), з вишу, свідоцтво про шлюб тощо",
            "Медичне страхування — для частини підстав",
            "Підтвердження житла і доходу — для частини підстав",
            "Підтвердження оплати державного мита (opłata skarbowa)",
        ],
        "wait_h": "Скільки чекати децизію",
        "wait_p": [
            "Чесно: у Śląski Urząd Wojewódzki справи часто тривають довше, ніж передбачає закон, — іноді багато місяців.",
            "Що допомагає: повний пакет документів з першого разу, вчасні відповіді на wezwania, а коли справа стоїть без руху — ponaglenie чи skarga.",
            "Поки справа триває, ваше перебування законне, якщо заяву подано вчасно і без формальних помилок.",
        ],
        "quote": "«Нарешті отримав decyzję (рішення) по карті побуту, на яке чекав три роки. З початку праці з дівчатами пройшов всього один місяць. Всім рекомендую!»",
        "quote_by": "Андрей Т. · відгук у Google",
        "refuse_h": "Чому відмовляють",
        "refuse": [
            "Неповний пакет документів або помилки в заяві",
            "Розбіжності між заявою і реальними умовами роботи",
            "Недостатній дохід або немає страхування — для підстав, де це вимагається",
            "Пропущений строк відповіді на wezwanie",
            "Заяву подано вже після закінчення легального перебування",
        ],
        "help_h": "Чим ми допомагаємо",
        "help": [
            "Оцінюємо шанси ще до подачі",
            "Готуємо і перевіряємо документи",
            "Заповнюємо і подаємо заяву в MOS",
            "Спілкуємося з роботодавцем",
            "Відповідаємо на wezwania, пишемо ponaglenia i skargi",
            "Пояснюємо все українською, російською, польською чи англійською",
        ],
        "photo_alt": "Клієнтка Kropka PL з отриманою картою побуту біля Śląski Urząd Wojewódzki у Катовіце",
        "photo_cap": "Карта побуту отримана · грудень 2026",
        "faq_h": "Часті питання",
        "faq": [
            ("Чи можна подати, якщо віза чи попередня карта скоро закінчується?",
             "Так, головне — подати заяву до останнього дня легального перебування. Але краще не відкладати: на підготовку документів потрібен час."),
            ("Чи законно я перебуваю в Польщі, поки чекаю децизію?",
             "Якщо заяву подано вчасно і без формальних помилок — так, до завершення справи."),
            ("Чи обов'язково приходити в urząd?",
             "Так, особисто — щоб здати відбитки пальців і отримати карту. Більшість інших питань вирішуємо онлайн і по телефону."),
            ("Скільки коштує супровід?",
             "Ціну називаємо після розбору ситуації: вона залежить від підстави і складності справи. Без несподіваних рахунків."),
            ("Ви допомагаєте тільки жителям Катовіце?",
             "Ні. Справи всього Сілезького воєводства — Хожув, Сосновець, Гливіце, Бита, Тихи та інші міста — веде Śląski Urząd Wojewódzki у Катовіце. З ними ми теж працюємо."),
        ],
        "cta_h": 'Розберемо вашу ситуацію <span class="accent">по телефону</span>',
        "cta_p": "Зателефонуйте або залиште заявку — скажемо, на якій підставі подаватися, які документи потрібні і з чого почати.",
        "hours": "Пн–Пт 9:00–17:00",
        "also_h": "Інші послуги",
        "also": [("Усі послуги Kropka.pl", "/ua/#services")],
        "mobile_call": "Зателефонувати",
        "footer_copy": "© 2025 Kropka.pl · Ставимо крапку у питаннях легалізації.",
    },
    "ru": {
        "home": "/",
        "homepage_file": "index.html",
        "out": f"{SLUG}/index.html",
        "locale": "ru_RU",
        "title": "Карта побыту в Катовице — документы, сроки, сопровождение | Kropka.pl",
        "desc": "Карта побыту в Катовице: кто может подать, какие документы нужны, как проходит подача через MOS и сколько ждать децизию в Śląski Urząd Wojewódzki. Тел. +48 539 408 468.",
        "nav": ["Услуги", "Как работаем", "О нас", "Контакты"],
        "nav_cta": "Оставить заявку",
        "crumbs": ["Главная", "Карта побыту в Катовице"],
        "eyebrow": "Karta pobytu · Katowice",
        "h1": 'Карта побыту<br/><span class="accent">в Катовице</span>',
        "lead": "Готовим документы, подаём заявление и сопровождаем дело в Śląski Urząd Wojewódzki до получения карты. Говорим на украинском, русском, польском и английском. Офис в центре Катовице.",
        "btn_call": f"Позвонить {PHONE_H}",
        "btn_form": "Оставить заявку",
        "what_h": "Что такое карта побыту",
        "what_p": [
            "Карта побыту (karta pobytu) — документ, который подтверждает ваше право жить в Польше. Чаще всего речь идёт о разрешении на временное пребывание (pobyt czasowy): его выдают на срок до 3 лет на конкретном основании — работа, учёба, семья или своя фирма.",
            "После нескольких лет легального пребывания можно думать о следующем шаге: постоянное пребывание (pobyt stały) или карта резидента ЕС.",
        ],
        "grounds_h": "На каком основании можно подать",
        "grounds": [
            ("Работа", "Pobyt czasowy i praca — самое частое основание. Нужен работодатель, который подтвердит условия трудоустройства."),
            ("Учёба", "Для студентов польских вузов: нужно подтверждение учёбы и средства на проживание."),
            ("Семья", "Łączenie rodzin — для супругов и детей иностранца, который легально живёт в Польше, а также для супругов граждан Польши."),
            ("Своя фирма", "Для тех, кто ведёт бизнес в Польше: JDG или sp. z o.o."),
            ("CUKR", "Отдельная карта для граждан Украины со статусом UKR. Подходит не всем — проверим вашу ситуацию."),
        ],
        "steps_h": "Как проходит процедура в Катовице",
        "steps": [
            ("Разбор ситуации", "Проверяем основание, срок вашего легального пребывания и возможные риски."),
            ("Документы", "Составляем список под ваше основание, проверяем каждый документ, при необходимости связываемся с работодателем."),
            ("Подача через MOS", "С 27 апреля 2026 года заявление подаётся только электронно, через новый портал MOS. Подать его нужно до окончания вашего легального пребывания."),
            ("Визит в urząd", "В Śląski Urząd Wojewódzki нужно лично сдать отпечатки пальцев."),
            ("Ожидание и wezwania", "Urząd может запросить дополнительные документы (wezwanie). Ответить нужно в срок — мы за этим следим."),
            ("Децизия и карта", "После положительной децизии карту изготавливают, и вы получаете её в urzędzie."),
        ],
        "docs_h": "Какие документы нужны",
        "docs_intro": "Базовый набор. Точный список зависит от основания — мы составляем его под вашу ситуацию.",
        "docs": [
            "Паспорт",
            "Фотография",
            "Заявление (wniosek) в системе MOS",
            "Документ-основание: от работодателя (załącznik nr 1), из вуза, свидетельство о браке и т. д.",
            "Медицинская страховка — для части оснований",
            "Подтверждение жилья и дохода — для части оснований",
            "Подтверждение оплаты госпошлины (opłata skarbowa)",
        ],
        "wait_h": "Сколько ждать децизию",
        "wait_p": [
            "Честно: в Śląski Urząd Wojewódzki дела часто идут дольше, чем предусматривает закон, — иногда много месяцев.",
            "Что помогает: полный пакет документов с первого раза, своевременные ответы на wezwania, а когда дело стоит без движения — ponaglenie или skarga.",
            "Пока дело идёт, ваше пребывание законно, если заявление подано вовремя и без формальных ошибок.",
        ],
        "quote": "«Нарешті отримав decyzję (рішення) по карті побуту, на яке чекав три роки. З початку праці з дівчатами пройшов всього один місяць. Всім рекомендую!»",
        "quote_by": "Андрей Т. · отзыв в Google",
        "refuse_h": "Почему отказывают",
        "refuse": [
            "Неполный пакет документов или ошибки в заявлении",
            "Расхождения между заявлением и реальными условиями работы",
            "Недостаточный доход или нет страховки — для оснований, где это требуется",
            "Пропущен срок ответа на wezwanie",
            "Заявление подано уже после окончания легального пребывания",
        ],
        "help_h": "Чем мы помогаем",
        "help": [
            "Оцениваем шансы ещё до подачи",
            "Готовим и проверяем документы",
            "Заполняем и подаём заявление в MOS",
            "Общаемся с работодателем",
            "Отвечаем на wezwania, пишем ponaglenia i skargi",
            "Объясняем всё на украинском, русском, польском или английском",
        ],
        "photo_alt": "Клиентка Kropka PL с полученной картой побыту у Śląski Urząd Wojewódzki в Катовице",
        "photo_cap": "Карта побыту получена · декабрь 2026",
        "faq_h": "Частые вопросы",
        "faq": [
            ("Можно ли подать, если виза или прошлая карта скоро заканчивается?",
             "Да, главное — подать заявление до последнего дня легального пребывания. Но лучше не откладывать: на подготовку документов нужно время."),
            ("Законно ли я нахожусь в Польше, пока жду децизию?",
             "Если заявление подано вовремя и без формальных ошибок — да, до окончания дела."),
            ("Обязательно ли приходить в urząd?",
             "Да, лично — чтобы сдать отпечатки пальцев и получить карту. Большинство остальных вопросов решаем онлайн и по телефону."),
            ("Сколько стоит сопровождение?",
             "Цену называем после разбора ситуации: она зависит от основания и сложности дела. Без неожиданных счетов."),
            ("Вы помогаете только жителям Катовице?",
             "Нет. Дела всего Силезского воеводства — Хожув, Сосновец, Гливице, Бытом, Тыхы и другие города — ведёт Śląski Urząd Wojewódzki в Катовице. С ними мы тоже работаем."),
        ],
        "cta_h": 'Разберём вашу ситуацию <span class="accent">по телефону</span>',
        "cta_p": "Позвоните или оставьте заявку — скажем, на каком основании подаваться, какие документы нужны и с чего начать.",
        "hours": "Пн–Пт 9:00–17:00",
        "also_h": "Другие услуги",
        "also": [("Все услуги Kropka.pl", "/#services")],
        "mobile_call": "Позвонить",
        "footer_copy": "© 2025 Kropka.pl · Ставим точку в вопросах легализации.",
    },
}

EXTRA_CSS = """
    /* ── SERVICE PAGE ── */
    .sp-hero { padding: 140px 0 72px; position: relative; overflow: hidden; border-bottom: 1px solid var(--border); }
    .sp-crumbs { font-size: 12px; color: var(--muted); margin-bottom: 28px; font-family: 'Space Mono', monospace; letter-spacing: .04em; }
    .sp-crumbs a { color: var(--muted); transition: color .2s; }
    .sp-crumbs a:hover { color: var(--gold); }
    .sp-crumbs span { margin: 0 8px; opacity: .5; }
    .sp-hero h1 { font-size: clamp(40px, 6vw, 76px); font-weight: 700; line-height: 1.02; letter-spacing: -0.03em; color: var(--text-bright); margin-bottom: 24px; }
    .sp-hero h1 .accent { color: var(--gold); }
    .sp-lead { font-size: 17px; line-height: 1.75; color: var(--text); max-width: 640px; margin-bottom: 36px; }
    .sp-section { padding: 72px 0; border-bottom: 1px solid var(--border); }
    .sp-section.alt { background: var(--surface); }
    .sp-section h2 { font-size: clamp(26px, 3.4vw, 40px); font-weight: 700; letter-spacing: -0.03em; color: var(--text-bright); line-height: 1.1; margin-bottom: 28px; max-width: 820px; }
    .sp-text { max-width: 760px; }
    .sp-text p { font-size: 16px; line-height: 1.8; color: var(--text); margin-bottom: 16px; }
    .sp-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; }
    .sp-card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 24px; }
    .sp-card h3 { font-size: 18px; font-weight: 600; color: var(--gold); margin-bottom: 10px; }
    .sp-card p { font-size: 14px; line-height: 1.7; color: var(--text); }
    .sp-steps { list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px; counter-reset: st; }
    .sp-steps li { counter-increment: st; background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 24px; }
    .sp-steps li::before { content: counter(st, decimal-leading-zero); display: block; font-family: 'Space Mono', monospace; font-size: 12px; color: var(--gold); letter-spacing: .1em; margin-bottom: 10px; }
    .sp-steps h3 { font-size: 17px; font-weight: 600; color: var(--text-bright); margin-bottom: 8px; }
    .sp-steps p { font-size: 14px; line-height: 1.7; color: var(--text); }
    .sp-list { list-style: none; max-width: 760px; }
    .sp-list li { position: relative; padding: 12px 0 12px 28px; font-size: 16px; line-height: 1.6; color: var(--text); border-bottom: 1px solid var(--border); }
    .sp-list li::before { content: ''; position: absolute; left: 4px; top: 21px; width: 8px; height: 8px; border-radius: 50%; background: var(--gold); }
    .sp-intro { font-size: 15px; color: var(--muted); margin-bottom: 18px; max-width: 760px; line-height: 1.7; }
    .sp-split { display: grid; grid-template-columns: 1.3fr 1fr; gap: 48px; align-items: start; }
    .sp-quote { margin-top: 24px; background: var(--card); border: 1px solid var(--border); border-left: 3px solid var(--gold); border-radius: 12px; padding: 22px 24px; }
    .sp-quote blockquote { font-size: 15px; line-height: 1.7; color: var(--text-bright); font-style: italic; margin-bottom: 10px; }
    .sp-quote figcaption { font-size: 12px; color: var(--muted); }
    .sp-quote .stars { color: var(--gold); margin-right: 8px; letter-spacing: 2px; }
    .sp-photo { border-radius: 14px; overflow: hidden; border: 1px solid var(--border); background: var(--card); }
    .sp-photo img { display: block; width: 100%; height: auto; aspect-ratio: 4/5; object-fit: cover; object-position: center 75%; }
    .sp-photo figcaption { font-size: 12px; color: var(--muted); padding: 12px 16px; font-family: 'Space Mono', monospace; }
    .sp-cta-box { background: var(--surface); border: 1px solid var(--border); border-radius: 16px; padding: 48px; }
    .sp-cta-box h2 .accent { color: var(--gold); }
    .sp-cta-box p { font-size: 15px; line-height: 1.8; color: var(--muted); margin-bottom: 28px; max-width: 640px; }
    .sp-cta-meta { margin-top: 22px; font-size: 13px; color: var(--muted); line-height: 1.8; }
    .sp-also { margin-top: 28px; font-size: 14px; }
    .sp-also a { color: var(--gold); border-bottom: 1px solid rgba(201,169,110,.35); }
    .mobile-call { display: none; }
    .mobile-call.hidden { opacity: 0; pointer-events: none; transform: translateY(20px); }
    @media (max-width: 768px) {
      .sp-hero { padding: 110px 0 48px; }
      .sp-section { padding: 52px 0; }
      .sp-split { grid-template-columns: 1fr; gap: 28px; }
      .sp-cta-box { padding: 28px 22px; }
      .mobile-call { display: flex; position: fixed; left: 12px; right: 12px; bottom: 12px; z-index: 90; justify-content: center; align-items: center; gap: 8px; background: var(--gold); color: #0c1710; font-weight: 700; font-size: 15px; padding: 14px; border-radius: 10px; box-shadow: 0 8px 30px rgba(0,0,0,.45); transition: opacity .25s, transform .25s; }
      footer { padding-bottom: 90px; }
    }
"""

PHONE_SVG = '<svg fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" viewbox="0 0 24 24" width="16" height="16"><path d="M22 16.92v3a2 2 0 01-2.18 2 19.79 19.79 0 01-8.63-3.07A19.5 19.5 0 013.07 9.81a19.79 19.79 0 01-3.07-8.67A2 2 0 012 1h3a2 2 0 012 1.72c.127.96.361 1.903.7 2.81a2 2 0 01-.45 2.11L6.09 8.91a16 16 0 006 6l1.27-1.27a2 2 0 012.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0122 16.92z"></path></svg>'
CHEVRON = '<span class="chevron"><svg style="width:10px;height:10px;fill:none;stroke:currentColor;stroke-width:2.5" viewbox="0 0 24 24"><path d="M6 9l6 6 6-6"></path></svg></span>'


def between(text, start, end):
    i = text.index(start)
    j = text.index(end, i)
    return text[i:j]


def lang_switch(lang, cls):
    ru = URLS["ru"].replace("https://kropkapl.com", "")
    ua = URLS["uk"].replace("https://kropkapl.com", "")
    a = lambda href, label, active: f'<a class="{cls}{" active" if active else ""}" href="{href}">{label}</a>'
    dot = '<span class="dot">·</span>'
    return dot.join([a(ru, "RU", lang == "ru"), a(ua, "UA", lang == "uk"), a("/pl/", "PL", False), a("/en/", "EN", False)])


def schema(lang, t):
    url = URLS[lang]
    home = "https://kropkapl.com" + t["home"]
    data = [
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": t["crumbs"][0], "item": home},
                {"@type": "ListItem", "position": 2, "name": t["crumbs"][1], "item": url},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "Service",
            "name": t["crumbs"][1],
            "serviceType": "Karta pobytu",
            "url": url,
            "areaServed": {"@type": "AdministrativeArea", "name": "Województwo śląskie"},
            "provider": {
                "@type": "LocalBusiness",
                "name": "Kropka.pl",
                "url": home,
                "telephone": PHONE,
                "address": {
                    "@type": "PostalAddress",
                    "streetAddress": "al. Wojciecha Korfantego 2/211",
                    "addressLocality": "Katowice",
                    "postalCode": "40-004",
                    "addressCountry": "PL",
                },
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in t["faq"]
            ],
        },
    ]
    return "\n".join(
        f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in data
    )


def build(lang):
    t = T[lang]
    home_html = (ROOT / t["homepage_file"]).read_text(encoding="utf-8")
    style = between(home_html, "<style>", "</style>")
    consent = between(home_html, "// ── COOKIE CONSENT", "// ── FORM SUBMIT")
    banner = home_html[home_html.index("<!-- COOKIE BANNER -->"):home_html.index("</body>")]
    url = URLS[lang]
    h = t["home"]

    grounds = "".join(f'<div class="sp-card reveal"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["grounds"])
    steps = "".join(f'<li class="reveal"><h3>{a}</h3><p>{b}</p></li>' for a, b in t["steps"])
    lst = lambda items: '<ul class="sp-list">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
    faq = "".join(
        f'<details class="reveal"><summary><span>{q}</span>{CHEVRON}</summary><p>{a}</p></details>'
        for q, a in t["faq"]
    )
    also = " · ".join(f'<a href="{href}">{label}</a>' for label, href in t["also"])
    paras = lambda ps: "".join(f"<p>{p}</p>" for p in ps)

    html = f"""<!DOCTYPE html>
<html lang="{'uk' if lang == 'uk' else 'ru'}">
<head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>{t['title']}</title>
<meta content="{t['desc']}" name="description"/>
<link href="/favicon.ico" rel="icon" type="image/x-icon"/>
<link href="{url}" rel="canonical"/>
<meta content="{url}" property="og:url"/>
<meta content="{t['title']}" property="og:title"/>
<meta content="{t['desc']}" property="og:description"/>
<meta content="https://kropkapl.com/img/result-1.jpg" property="og:image"/>
<meta content="website" property="og:type"/><meta content="{t['locale']}" property="og:locale"/>
<link href="{URLS['ru']}" hreflang="ru" rel="alternate"/><link href="{URLS['uk']}" hreflang="uk" rel="alternate"/><link href="{URLS['ru']}" hreflang="x-default" rel="alternate"/>
{schema(lang, t)}
<link href="https://fonts.googleapis.com" rel="preconnect"/>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&amp;family=Space+Mono:wght@400;700&amp;display=swap" rel="stylesheet"/>
{style}{EXTRA_CSS}  </style>
</head>
<body>
<!-- NAV -->
<nav>
<div class="container">
<div class="nav-inner">
<a class="nav-logo" href="{h}">
<div class="nav-logo-dot"></div>
<span class="nav-logo-name">Kropka<span>.pl</span></span>
</a>
<div class="nav-links">
<a href="{h}#services">{t['nav'][0]}</a>
<a href="{h}#process">{t['nav'][1]}</a>
<a href="{h}#about">{t['nav'][2]}</a>
<a href="{h}#contact">{t['nav'][3]}</a>
</div>
<div class="nav-right">
<div class="lang-switcher">{lang_switch(lang, 'lang-btn')}</div>
<a class="btn-cta" href="{h}#contact-form">{t['nav_cta']}</a>
</div>
</div>
</div>
</nav>
<main>
<section class="sp-hero" id="top">
<div class="hero-grid-bg"></div>
<div class="hero-glow"></div>
<div class="container hero-content">
<div class="sp-crumbs"><a href="{h}">{t['crumbs'][0]}</a><span>/</span>{t['crumbs'][1]}</div>
<div class="hero-eyebrow"><div class="hero-eyebrow-line"></div><span class="hero-eyebrow-text">{t['eyebrow']}</span></div>
<h1>{t['h1']}</h1>
<p class="sp-lead">{t['lead']}</p>
<div class="hero-actions">
<a class="btn-primary" href="tel:{PHONE}">{PHONE_SVG} {t['btn_call']}</a>
<a class="btn-ghost" href="{h}#contact-form">{t['btn_form']}</a>
</div>
</div>
</section>

<section class="sp-section">
<div class="container sp-split">
<div class="sp-text reveal"><h2>{t['what_h']}</h2>{paras(t['what_p'])}</div>
<figure class="sp-photo reveal"><img alt="{t['photo_alt']}" height="1200" loading="lazy" src="/img/result-1.jpg" width="900"/><figcaption>{t['photo_cap']}</figcaption></figure>
</div>
</section>

<section class="sp-section alt">
<div class="container"><h2 class="reveal">{t['grounds_h']}</h2><div class="sp-cards">{grounds}</div></div>
</section>

<section class="sp-section">
<div class="container"><h2 class="reveal">{t['steps_h']}</h2><ol class="sp-steps">{steps}</ol></div>
</section>

<section class="sp-section alt">
<div class="container"><h2 class="reveal">{t['docs_h']}</h2><p class="sp-intro">{t['docs_intro']}</p>{lst(t['docs'])}</div>
</section>

<section class="sp-section">
<div class="container"><div class="sp-text"><h2 class="reveal">{t['wait_h']}</h2>{paras(t['wait_p'])}
<figure class="sp-quote reveal"><blockquote>{t['quote']}</blockquote><figcaption><span class="stars">★★★★★</span>{t['quote_by']}</figcaption></figure>
</div></div>
</section>

<section class="sp-section alt">
<div class="container"><h2 class="reveal">{t['refuse_h']}</h2>{lst(t['refuse'])}</div>
</section>

<section class="sp-section">
<div class="container"><h2 class="reveal">{t['help_h']}</h2>{lst(t['help'])}</div>
</section>

<section class="faq">
<div class="container">
<h2 class="reveal">{t['faq_h']}</h2>
<div class="faq-list">{faq}</div>
</div>
</section>

<section class="sp-section">
<div class="container">
<div class="sp-cta-box reveal">
<h2>{t['cta_h']}</h2>
<p>{t['cta_p']}</p>
<div class="hero-actions">
<a class="btn-primary" href="tel:{PHONE}">{PHONE_SVG} {t['btn_call']}</a>
<a class="btn-ghost" href="{h}#contact-form">{t['btn_form']}</a>
</div>
<div class="sp-cta-meta">al. Wojciecha Korfantego 2/211, 40-004 Katowice · {t['hours']}</div>
<div class="sp-also">{t['also_h']}: {also}</div>
</div>
</div>
</section>
</main>
<a class="mobile-call hidden" href="tel:{PHONE}">{PHONE_SVG} {t['mobile_call']} {PHONE_H}</a>
<!-- FOOTER -->
<footer>
<div class="container">
<div class="footer-inner">
<a class="footer-logo" href="{h}">
<div class="footer-logo-dot"></div>
<span class="footer-logo-name">Kropka<span>.pl</span></span>
</a>
<div class="footer-copy">{t['footer_copy']}</div>
<div class="footer-lang">{lang_switch(lang, 'footer-lang-btn')}</div>
</div>
<div class="footer-bottom">
<div class="footer-legal">
<a href="/regulamin.html">Regulamin</a>
<a href="/politykacookies.html">Polityka Cookies</a>
<a href="/politykabezpieczenstwa.html">Polityka bezpieczeństwa</a>
<a href="/rodo.html">RODO</a>
<a href="/ofirmie.html">O firmie</a>
</div>
<div style="font-size:11px; color:#7a8a7e; margin-top:12px; text-align:center;">VIKTORIIA YUDINA KROPKA PL · al. Wojciecha Korfantego 2/211, 40-004 Katowice · NIP: 6252504832</div>
</div>
</div>
</footer>
<script>
  const nav = document.querySelector('nav');
  const mc = document.querySelector('.mobile-call');
  window.addEventListener('scroll', () => {{ nav.classList.toggle('scrolled', window.scrollY > 60); mc.classList.toggle('hidden', window.scrollY < 450); }});
  const revealObserver = new IntersectionObserver((entries) => {{
    entries.forEach(e => {{ if (e.isIntersecting) {{ e.target.classList.add('visible'); revealObserver.unobserve(e.target); }} }});
  }}, {{ threshold: 0.12 }});
  document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));

  {consent.rstrip()}
</script>
{banner}</body>
</html>
"""
    out = ROOT / t["out"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", out.relative_to(ROOT), len(html), "bytes")


if __name__ == "__main__":
    for lang in ("uk", "ru"):
        build(lang)
