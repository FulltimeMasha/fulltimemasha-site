# WARNING (2026-12-29): home and ugc RU/IT pages were rebuilt by a newer design
# pipeline (fm-new.css) that these maps no longer match. Running this script
# regenerates them from the old EN sources and REGRESSES translations.
# Edit localized pages by hand until the maps are rebuilt.
#!/usr/bin/env python3
# Build RU/IT versions of the 4 pages + insert EN/RU/IT switcher everywhere.
import os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PAGES = {  # slug -> (source file, path prefix in urls)
    'home': 'index.html',
    'ugc': 'ugc/index.html',
    'mediakit': 'mediakit/index.html',
    'steps': 'steps/index.html',
}
URLS = {  # slug -> url per lang
    'home': {'en': '/', 'ru': '/ru/', 'it': '/it/'},
    'ugc': {'en': '/ugc', 'ru': '/ru/ugc', 'it': '/it/ugc'},
    'mediakit': {'en': '/mediakit', 'ru': '/ru/mediakit', 'it': '/it/mediakit'},
    'steps': {'en': '/steps', 'ru': '/ru/steps', 'it': '/it/steps'},
}

def switcher(slug, cur):
    links = []
    for lang in ('en', 'ru', 'it'):
        label = lang.upper()
        if lang == cur:
            links.append(f'<span style="text-decoration: underline; text-underline-offset: 4px">{label}</span>')
        else:
            links.append(f'<a href="{URLS[slug][lang]}" style="text-decoration: none">{label}</a>')
    return '<span class="cap" style="display: inline-flex; gap: 10px; align-items: center">' + ' · '.join(links) + '</span>'

def add_switcher(html, slug, cur):
    if 'switcher-done' in html:
        return html
    # insert before closing </header>
    return html.replace('</header>', switcher(slug, cur) + '\n</header><!-- switcher-done -->', 1)

# ---------- translation maps: raw fragment -> translated fragment ----------
HOME = {
 'ru': [
  ('<title>Fulltime Masha — Stories, projects & Kompot Club</title>', '<title>Fulltime Masha — Истории, проекты и Kompot Club</title>'),
  ('>About</a>', '>Обо мне</a>'), ('>Projects</a>', '>Проекты</a>'), ('>Club</a>', '>Клуб</a>'), ('>Media kit</a>', '>Медиакит</a>'),
  ('Fulltime boss, mom &amp; me', 'Фултайм-босс, мама и я'),
  ('The girl who keeps saying <span style="font-style: italic; background: #FBF3C4; padding: 0 12px; border-radius: 12px">yes</span> before she’s ready',
   'Девушка, которая говорит <span style="font-style: italic; background: #FBF3C4; padding: 0 12px; border-radius: 12px">да</span> раньше, чем будет готова'),
  ('I tell stories through content and build projects that make people feel something. Mom of five, one old sailboat and a catamaran dream.',
   'Я рассказываю истории через контент и строю проекты, от которых люди что-то чувствуют. Мама пятерых, одна старая парусная лодка и мечта о катамаране.'),
  ('>See my projects</a>', '>Смотреть проекты</a>'), ('>The club is coming →</a>', '>Клуб скоро откроется →</a>'),
  ('Stories are my <span style="font-style: italic">favorite</span> thing', 'Истории — моё <span style="font-style: italic">любимое</span> дело'),
  ('I create content and build projects that make people feel something — laugh, cry, or finally go for it. City media, wedding films, cartoons, a family series about our boat: if it has a story, I’m in.',
   'Я создаю контент и строю проекты, от которых люди что-то чувствуют — смеются, плачут или наконец решаются. Городское медиа, свадебные фильмы, мультики, семейный сериал про нашу лодку: если там есть история — я в деле.'),
  ('>boat, for now</div>', '>лодка, пока одна</div>'), ('>daughters</div>', '>дочерей</div>'), ('>audience built</div>', '>аудитория</div>'), ('letter-spacing: -2px">4</div><div style="font-size: 14px; color: #3d3940">languages · RU EN ES IT</div>', 'letter-spacing: -2px">4</div><div style="font-size: 14px; color: #3d3940">языка · RU EN ES IT</div>'),
  ('My <span style="font-style: italic">projects</span>', 'Мои <span style="font-style: italic">проекты</span>'),
  ('>My blog</span>', '>Мой блог</span>'),
  ('Family, boat life &amp; <span style="font-style: italic">brave steps</span> · EN RU IT', 'Семья, лодка и <span style="font-style: italic">смелые шаги</span> · EN RU IT'),
  ('Wedding, event &amp; <span style="font-style: italic">business</span> video', 'Свадьбы, события и <span style="font-style: italic">бизнес</span>-видео'),
  ('Fresh <span style="font-style: italic">city</span> media for the Triangle', 'Свежее <span style="font-style: italic">городское</span> медиа для Triangle'),
  ('>Kompot Club · soon</span>', '>Kompot Club · скоро</span>'),
  ('Girls’ club for <span style="font-style: italic; color: #F2C4CE">frequent</span> meetups', 'Женский клуб <span style="font-style: italic; color: #F2C4CE">частых</span> встреч'),
  ('AI <span style="font-style: italic">film &amp; animation</span> studio', 'Студия <span style="font-style: italic">кино и анимации</span> на AI'),
  ('>Now filming: a dark fantasy series</span>', '>Сейчас снимаем: тёмное фэнтези</span>'),
  ('Our family <span style="font-style: italic">painting</span> company', 'Наша семейная <span style="font-style: italic">малярная</span> компания'),
  ('Fulltime EP · songs in my own <span style="font-style: italic">voice</span>', 'Fulltime EP · песни моим <span style="font-style: italic">голосом</span>'),
  ('>Coming soon · waitlist open</span>', '>Скоро · лист ожидания открыт</span>'),
  ('For girls who sometimes “go drink kompot with friends.” A closed club for women in the Triangle — frequent meetups, real friends, by subscription.',
   'Для девушек, которые иногда «уходят пить компот с подругами». Закрытый клуб для женщин в Triangle — частые встречи, настоящие подруги, по подписке.'),
  ('>Join the waitlist</button>', '>Встать в лист ожидания</button>'),
  ('placeholder="Your name"', 'placeholder="Твоё имя"'), ('placeholder="Email or phone"', 'placeholder="Email или телефон"'),
  ('>For brands</span>', '>Для брендов</span>'),
  ('UGC <span style="font-style: italic">portfolio</span>', 'UGC-<span style="font-style: italic">портфолио</span>'),
  ('Mom of five, boat life, real home — videos that feel like a friend’s recommendation.', 'Мама пятерых, лодка, настоящий дом — видео, которые ощущаются как совет подруги.'),
  ('>See my work →</span>', '>Смотреть работы →</span>'),
  ('>Advertise with me</span>', '>Реклама у меня</span>'),
  ('Audience, rates and formats across EN · RU · IT.', 'Аудитория, цены и форматы на EN · RU · IT.'),
  ('>Take a peek →</a>', '>Заглянуть →</a>'),
  ('>Live a little braver.</span>', '>Живи чуть смелее.</span>'),
 ],
 'it': [
  ('<title>Fulltime Masha — Stories, projects & Kompot Club</title>', '<title>Fulltime Masha — Storie, progetti e Kompot Club</title>'),
  ('>About</a>', '>Chi sono</a>'), ('>Projects</a>', '>Progetti</a>'), ('>Club</a>', '>Club</a>'), ('>Media kit</a>', '>Media kit</a>'),
  ('Fulltime boss, mom &amp; me', 'Boss a tempo pieno, mamma e io'),
  ('The girl who keeps saying <span style="font-style: italic; background: #FBF3C4; padding: 0 12px; border-radius: 12px">yes</span> before she’s ready',
   'La ragazza che dice <span style="font-style: italic; background: #FBF3C4; padding: 0 12px; border-radius: 12px">sì</span> prima di essere pronta'),
  ('I tell stories through content and build projects that make people feel something. Mom of five, one old sailboat and a catamaran dream.',
   'Racconto storie attraverso i contenuti e costruisco progetti che fanno provare qualcosa. Mamma di cinque, una vecchia barca a vela e il sogno di un catamarano.'),
  ('>See my projects</a>', '>Vedi i miei progetti</a>'), ('>The club is coming →</a>', '>Il club sta arrivando →</a>'),
  ('Stories are my <span style="font-style: italic">favorite</span> thing', 'Le storie sono la mia <span style="font-style: italic">cosa</span> preferita'),
  ('I create content and build projects that make people feel something — laugh, cry, or finally go for it. City media, wedding films, cartoons, a family series about our boat: if it has a story, I’m in.',
   'Creo contenuti e costruisco progetti che fanno provare qualcosa — ridere, piangere o finalmente buttarsi. Media cittadino, film di matrimonio, cartoni, una serie familiare sulla nostra barca: se c’è una storia, ci sono.'),
  ('>boat, for now</div>', '>barca, per ora</div>'), ('>daughters</div>', '>figlie</div>'), ('>audience built</div>', '>pubblico</div>'), ('letter-spacing: -2px">4</div><div style="font-size: 14px; color: #3d3940">languages · RU EN ES IT</div>', 'letter-spacing: -2px">4</div><div style="font-size: 14px; color: #3d3940">lingue · RU EN ES IT</div>'),
  ('My <span style="font-style: italic">projects</span>', 'I miei <span style="font-style: italic">progetti</span>'),
  ('>My blog</span>', '>Il mio blog</span>'),
  ('Family, boat life &amp; <span style="font-style: italic">brave steps</span> · EN RU IT', 'Famiglia, vita in barca e <span style="font-style: italic">passi coraggiosi</span> · EN RU IT'),
  ('Wedding, event &amp; <span style="font-style: italic">business</span> video', 'Video per matrimoni, eventi e <span style="font-style: italic">business</span>'),
  ('Fresh <span style="font-style: italic">city</span> media for the Triangle', 'Media <span style="font-style: italic">cittadino</span> fresco per il Triangle'),
  ('>Kompot Club · soon</span>', '>Kompot Club · presto</span>'),
  ('Girls’ club for <span style="font-style: italic; color: #F2C4CE">frequent</span> meetups', 'Club per ragazze con incontri <span style="font-style: italic; color: #F2C4CE">frequenti</span>'),
  ('AI <span style="font-style: italic">film &amp; animation</span> studio', 'Studio di <span style="font-style: italic">cinema e animazione</span> AI'),
  ('>Now filming: a dark fantasy series</span>', '>Ora in lavorazione: una serie dark fantasy</span>'),
  ('Our family <span style="font-style: italic">painting</span> company', 'La nostra azienda familiare di <span style="font-style: italic">pittura</span>'),
  ('Fulltime EP · songs in my own <span style="font-style: italic">voice</span>', 'Fulltime EP · canzoni con la mia <span style="font-style: italic">voce</span>'),
  ('>Coming soon · waitlist open</span>', '>Presto · lista d’attesa aperta</span>'),
  ('For girls who sometimes “go drink kompot with friends.” A closed club for women in the Triangle — frequent meetups, real friends, by subscription.',
   'Per le ragazze che a volte “vanno a bere il kompot con le amiche”. Un club chiuso per donne nel Triangle — incontri frequenti, amiche vere, su abbonamento.'),
  ('>Join the waitlist</button>', '>Entra in lista d’attesa</button>'),
  ('placeholder="Your name"', 'placeholder="Il tuo nome"'), ('placeholder="Email or phone"', 'placeholder="Email o telefono"'),
  ('>For brands</span>', '>Per i brand</span>'),
  ('UGC <span style="font-style: italic">portfolio</span>', '<span style="font-style: italic">Portfolio</span> UGC'),
  ('Mom of five, boat life, real home — videos that feel like a friend’s recommendation.', 'Mamma di cinque, vita in barca, casa vera — video che sembrano il consiglio di un’amica.'),
  ('>See my work →</span>', '>Vedi i miei lavori →</span>'),
  ('>Advertise with me</span>', '>Pubblicità con me</span>'),
  ('Audience, rates and formats across EN · RU · IT.', 'Pubblico, prezzi e formati in EN · RU · IT.'),
  ('>Take a peek →</a>', '>Dai un’occhiata →</a>'),
  ('>Live a little braver.</span>', '>Vivi un po’ più coraggiosamente.</span>'),
 ],
}

UGC = {
 'ru': [
  ('<title>UGC — Fulltime Masha</title>', '<title>UGC — Fulltime Masha</title>'),
  ('>Work</a>', '>Работы</a>'), ('>What I make</a>', '>Что я делаю</a>'), ('>Let’s talk</a>', '>Обсудить</a>'),
  ('UGC creator · RU · EN · ES · IT', 'UGC-креатор · RU · EN · ES · IT'),
  ('I live in the USA with my family. I run my blogs in 4 languages — Russian, English, Spanish and Italian — on Instagram, Facebook, TikTok and YouTube.',
   'Я живу в США с семьёй. Веду блоги на 4 языках — русском, английском, испанском и итальянском — в Instagram, Facebook, TikTok и YouTube.'),
  ('Russian · YouTube', 'Русский · YouTube'), ('English · YouTube', 'Английский · YouTube'),
  ('Spanish · YouTube', 'Испанский · YouTube'), ('Italian · YouTube', 'Итальянский · YouTube'),
  ('>subscribers</div>', '>подписчиков</div>'),
  ('Newest video · <b>769 views</b> in the first 24 hours', 'Свежее видео · <b>769 просмотров</b> за первые 24 часа'),
  ('Newest video · <b>239 views</b> in the first 24 hours', 'Свежее видео · <b>239 просмотров</b> за первые 24 часа'),
  ('Newest video · <b>227 views</b> in the first 24 hours', 'Свежее видео · <b>227 просмотров</b> за первые 24 часа'),
  ('Newest video · <b>1.2K views</b> in the first 24 hours', 'Свежее видео · <b>1,2 тыс. просмотров</b> за первые 24 часа'),
  ('YouTube numbers checked live on December 29, 2026.', 'Цифры YouTube проверены вживую 29 декабря 2026.'),
  ('Real life, filmed <span style="font-style: italic; background: #FBF3C4; padding: 0 12px; border-radius: 12px">as it is</span>',
   'Настоящая жизнь, снятая <span style="font-style: italic; background: #FBF3C4; padding: 0 12px; border-radius: 12px">как есть</span>'),
  ('Videos that feel like a friend’s recommendation — filmed in our real life, with a story in every one.',
   'Видео, которые ощущаются как совет подруги, — сняты в нашей настоящей жизни, и в каждом есть история.'),
  ('>Work with me</a>', '>Работать со мной</a>'),
  ('>daughters who test everything</div>', '>дочерей тестируют всё</div>'), ('letter-spacing: -2px">4</div><div style="font-size: 14px; color: #3d3940">languages · RU EN ES IT</div>', 'letter-spacing: -2px">4</div><div style="font-size: 14px; color: #3d3940">языка · RU EN ES IT</div>'),
  ('>views on my past videos</div>', '>просмотров у моих видео</div>'), ('>sailboat set, always ready</div>', '>парусная лодка-сет всегда готова</div>'),
  ('Selected <span style="font-style: italic">work</span>', 'Избранные <span style="font-style: italic">работы</span>'),
  ('tap to play ↓', 'смотреть ↓'),
  ('>Home · [BRAND]</span>', '>Дом · [БРЕНД]</span>'), ('>Kids · [BRAND]</span>', '>Дети · [БРЕНД]</span>'), ('>Boat life · [BRAND]</span>', '>Лодка · [БРЕНД]</span>'), ('>AI apps · [BRAND]</span>', '>AI-приложения · [БРЕНД]</span>'),
  ('What I <span style="font-style: italic; color: #FBF3C4">make</span>', 'Что я <span style="font-style: italic; color: #FBF3C4">делаю</span>'),
  ('>UGC videos</div>', '>UGC-видео</div>'), ('Talking-head, unboxing, “day in my life”', 'Говорящая голова, распаковки, «день из моей жизни»'),
  ('>Hooks &amp; ad variations</div>', '>Хуки и рекламные варианты</div>'), ('Several openings to test per video', 'Несколько начал на тест для каждого видео'),
  ('>Voiceovers in 4 languages</div>', '>Озвучка на 4 языках</div>'), ('One video — US, Russian-speaking, Spanish and Italian audiences', 'Одно видео — аудитория США, русскоязычная, испанская и итальянская'),
  ('>Product photos</div>', '>Фото продуктов</div>'), ('Lifestyle shots at home and on the boat', 'Лайфстайл-кадры дома и на лодке'),
  ('>Family &amp; kids</span>', '>Семья и дети</span>'), ('>Home</span>', '>Дом</span>'), ('>Travel &amp; boats</span>', '>Путешествия и лодки</span>'), ('>Beauty &amp; self-care</span>', '>Бьюти и уход</span>'), ('>AI &amp; apps</span>', '>AI и приложения</span>'),
  ('How it <span style="font-style: italic">works</span>', 'Как это <span style="font-style: italic">работает</span>'),
  ('>You send the brief</h3>', '>Ты присылаешь бриф</h3>'), ('Product, goal, where it will run.', 'Продукт, цель, где будет крутиться.'),
  ('>I script &amp; film</h3>', '>Я пишу сценарий и снимаю</h3>'), ('Hooks first, real life around it.', 'Сначала хуки, вокруг — настоящая жизнь.'),
  ('>You get raw + edited</h3>', '>Ты получаешь исходники + монтаж</h3>'), ('Ready for ads and organic.', 'Готово для рекламы и органики.'),
  ('Rates <span style="font-style: italic">on request</span>', 'Цены <span style="font-style: italic">по запросу</span>'),
  ('Tell me about your product and I’ll send packages within 24 hours.', 'Расскажи о своём продукте — пришлю пакеты в течение 24 часов.'),
  ('>← Back to Masha</a>', '>← Назад к Маше</a>'),
 ],
 'it': [
  ('>Work</a>', '>Lavori</a>'), ('>What I make</a>', '>Cosa creo</a>'), ('>Let’s talk</a>', '>Parliamone</a>'),
  ('UGC creator · RU · EN · ES · IT', 'Creator UGC · RU · EN · ES · IT'),
  ('I live in the USA with my family. I run my blogs in 4 languages — Russian, English, Spanish and Italian — on Instagram, Facebook, TikTok and YouTube.',
   'Vivo negli USA con la mia famiglia. Porto avanti i miei blog in 4 lingue — russo, inglese, spagnolo e italiano — su Instagram, Facebook, TikTok e YouTube.'),
  ('Russian · YouTube', 'Russo · YouTube'), ('English · YouTube', 'Inglese · YouTube'),
  ('Spanish · YouTube', 'Spagnolo · YouTube'), ('Italian · YouTube', 'Italiano · YouTube'),
  ('>subscribers</div>', '>iscritti</div>'),
  ('Newest video · <b>769 views</b> in the first 24 hours', 'Video più recente · <b>769 visualizzazioni</b> nelle prime 24 ore'),
  ('Newest video · <b>239 views</b> in the first 24 hours', 'Video più recente · <b>239 visualizzazioni</b> nelle prime 24 ore'),
  ('Newest video · <b>227 views</b> in the first 24 hours', 'Video più recente · <b>227 visualizzazioni</b> nelle prime 24 ore'),
  ('Newest video · <b>1.2K views</b> in the first 24 hours', 'Video più recente · <b>1,2 mila visualizzazioni</b> nelle prime 24 ore'),
  ('YouTube numbers checked live on December 29, 2026.', 'Numeri YouTube verificati dal vivo il 29 dicembre 2026.'),
  ('Real life, filmed <span style="font-style: italic; background: #FBF3C4; padding: 0 12px; border-radius: 12px">as it is</span>',
   'La vita vera, filmata <span style="font-style: italic; background: #FBF3C4; padding: 0 12px; border-radius: 12px">com’è</span>'),
  ('Videos that feel like a friend’s recommendation — filmed in our real life, with a story in every one.',
   'Video che sembrano il consiglio di un’amica — girati nella nostra vita vera, con una storia in ognuno.'),
  ('>Work with me</a>', '>Lavora con me</a>'),
  ('>daughters who test everything</div>', '>figlie che testano tutto</div>'), ('letter-spacing: -2px">4</div><div style="font-size: 14px; color: #3d3940">languages · RU EN ES IT</div>', 'letter-spacing: -2px">4</div><div style="font-size: 14px; color: #3d3940">lingue · RU EN ES IT</div>'),
  ('>views on my past videos</div>', '>visualizzazioni dei miei video</div>'), ('>sailboat set, always ready</div>', '>set in barca a vela, sempre pronto</div>'),
  ('Selected <span style="font-style: italic">work</span>', 'Lavori <span style="font-style: italic">selezionati</span>'),
  ('tap to play ↓', 'guarda ↓'),
  ('>Home · [BRAND]</span>', '>Casa · [BRAND]</span>'), ('>Kids · [BRAND]</span>', '>Bambini · [BRAND]</span>'), ('>Boat life · [BRAND]</span>', '>Vita in barca · [BRAND]</span>'), ('>AI apps · [BRAND]</span>', '>App AI · [BRAND]</span>'),
  ('What I <span style="font-style: italic; color: #FBF3C4">make</span>', 'Cosa <span style="font-style: italic; color: #FBF3C4">creo</span>'),
  ('>UGC videos</div>', '>Video UGC</div>'), ('Talking-head, unboxing, “day in my life”', 'Talking-head, unboxing, “un giorno nella mia vita”'),
  ('>Hooks &amp; ad variations</div>', '>Hook e varianti pubblicitarie</div>'), ('Several openings to test per video', 'Diverse aperture da testare per ogni video'),
  ('>Voiceovers in 4 languages</div>', '>Voiceover in 4 lingue</div>'), ('One video — US, Russian-speaking, Spanish and Italian audiences', 'Un video — pubblico USA, di lingua russa, spagnola e italiana'),
  ('>Product photos</div>', '>Foto prodotto</div>'), ('Lifestyle shots at home and on the boat', 'Scatti lifestyle a casa e in barca'),
  ('>Family &amp; kids</span>', '>Famiglia e bambini</span>'), ('>Home</span>', '>Casa</span>'), ('>Travel &amp; boats</span>', '>Viaggi e barche</span>'), ('>Beauty &amp; self-care</span>', '>Beauty e cura di sé</span>'), ('>AI &amp; apps</span>', '>AI e app</span>'),
  ('How it <span style="font-style: italic">works</span>', 'Come <span style="font-style: italic">funziona</span>'),
  ('>You send the brief</h3>', '>Mandami il brief</h3>'), ('Product, goal, where it will run.', 'Prodotto, obiettivo, dove verrà pubblicato.'),
  ('>I script &amp; film</h3>', '>Scrivo e giro io</h3>'), ('Hooks first, real life around it.', 'Prima gli hook, intorno la vita vera.'),
  ('>You get raw + edited</h3>', '>Ricevi raw + montato</h3>'), ('Ready for ads and organic.', 'Pronto per ads e organico.'),
  ('Rates <span style="font-style: italic">on request</span>', 'Prezzi <span style="font-style: italic">su richiesta</span>'),
  ('Tell me about your product and I’ll send packages within 24 hours.', 'Raccontami il tuo prodotto e ti mando i pacchetti entro 24 ore.'),
  ('>← Back to Masha</a>', '>← Torna da Masha</a>'),
 ],
}

MK = {
 'ru': [
  ('<title>Media kit — Fulltime Masha</title>', '<title>Медиакит — Fulltime Masha</title>'),
  ('>UGC portfolio →</a>', '>UGC-портфолио →</a>'),
  ('>Advertise with me</span>', '>Реклама у меня</span>'),
  ('I’m putting together audience numbers, formats and rates for EN · RU · IT. Want it first?', 'Я собираю цифры аудитории, форматы и цены для EN · RU · IT. Хочешь получить первым?'),
  ('>Audience</span>', '>Аудитория</span>'), ('>Kompot Club events</span>', '>События Kompot Club</span>'), ('>Rates</span>', '>Цены</span>'),
  ('placeholder="your work email"', 'placeholder="твой рабочий email"'),
  ('>Send it to me first</button>', '>Пришли мне первым</button>'),
  ('>or write: fulltimemasha@gmail.com</a>', '>или напиши: fulltimemasha@gmail.com</a>'),
  ('>← Back to Masha</a>', '>← Назад к Маше</a>'),
  ('>Live a little braver</span>', '>Живи чуть смелее</span>'),
 ],
 'it': [
  ('>UGC portfolio →</a>', '>Portfolio UGC →</a>'),
  ('>Advertise with me</span>', '>Pubblicità con me</span>'),
  ('I’m putting together audience numbers, formats and rates for EN · RU · IT. Want it first?', 'Sto preparando numeri del pubblico, formati e prezzi per EN · RU · IT. Vuoi riceverlo per primo?'),
  ('>Audience</span>', '>Pubblico</span>'), ('>Kompot Club events</span>', '>Eventi Kompot Club</span>'), ('>Rates</span>', '>Prezzi</span>'),
  ('placeholder="your work email"', 'placeholder="la tua email di lavoro"'),
  ('>Send it to me first</button>', '>Mandamelo per primo</button>'),
  ('>or write: fulltimemasha@gmail.com</a>', '>oppure scrivi: fulltimemasha@gmail.com</a>'),
  ('>← Back to Masha</a>', '>← Torna da Masha</a>'),
  ('>Live a little braver</span>', '>Vivi un po’ più coraggiosamente</span>'),
 ],
}

STEPS = {
 'ru': [
  ('<title>Steal My Steps — Fulltime Masha</title>', '<title>Укради мои шаги — Fulltime Masha</title>'),
  ('>About</a>', '>Обо мне</a>'), ('>Projects</a>', '>Проекты</a>'), ('>Club</a>', '>Клуб</a>'), ('>Media kit</a>', '>Медиакит</a>'),
  ('FulltimeMasha · templates &amp; systems', 'FulltimeMasha · шаблоны и системы'),
  ('I use AI to get my life together and buy my <span style="font-style: italic; background: #FBF3C4; padding: 0 12px; border-radius: 12px">dream yacht</span>',
   'Использую AI, чтобы наладить свою жизнь и купить <span style="font-style: italic; background: #FBF3C4; padding: 0 12px; border-radius: 12px">яхту мечты</span>'),
  ('content creator · mom · entrepreneur', 'контент-креатор · мама · предпринимательница'),
  ('>goals</span>', '>цели</span>'), ('>small steps</span>', '>маленькие шаги</span>'), ('>money under control</span>', '>финансы под контролем</span>'),
  ('Steal my <span style="font-style: italic">steps</span>', 'Укради <span style="font-style: italic">мои шаги</span>'),
  ('I keep updating this page whenever I find something genuinely useful, so save it right away. Here I collect everything that has actually worked for me: prompts, tools, services, frameworks and step-by-step instructions. Just take them and repeat them yourself. Start with STEP 01 — everything else will build on it.',
   'Я обновляю эту страницу по мере того, как нахожу что-то реально полезное, поэтому лучше сохрани её сразу. Здесь я собираю всё, что сработало у меня на практике: промпты, инструменты, сервисы, схемы и пошаговые инструкции. Можно просто брать и повторять у себя. Начни с ШАГА 01 — дальше всё будет строиться уже на нём.'),
  ('Every step is a card below. Tap a card and repeat it yourself.', 'Каждый шаг — карточка ниже. Нажимай на карточку и повторяй у себя.'),
  ('>Step 01</span>', '>Шаг 01</span>'), ('>Step 02</span>', '>Шаг 02</span>'), ('>Step 03 · soon</span>', '>Шаг 03 · скоро</span>'),
  ('Let AI think like the <span style="font-style: italic">CEO</span> of your life', 'Пусть AI думает как <span style="font-style: italic">CEO</span> твоей жизни'),
  ('from mess to plan · free prompt · pdf inside', 'из хаоса — в план · бесплатный промпт · pdf внутри'),
  ('Discover your <span style="font-style: italic">perfect</span> side hustle', 'Найди свой <span style="font-style: italic">идеальный</span> сайд-хастл'),
  ('from mess — to a plan · free prompt · file inside', 'из хаоса — в план · бесплатный промпт · файл внутри'),
  ('Coming <span style="font-style: italic">soon</span>', 'Скоро <span style="font-style: italic">будет</span>'),
  ('a new step is in the making', 'новый шаг уже делается'),
  ('xx Masha · live a little bolder', 'xx Masha · живи чуть смелее'),
  ('Thank you for <span style="font-style: italic">being here</span>', 'Спасибо, что вы <span style="font-style: italic">здесь</span>'),
  ('If anything on this page turned out useful for you — write to me and tell me what exactly worked or what you liked most. I really do read those messages, and they help me understand what to do next. Have a question, an idea, feedback or a wish for the next step? Message me in DM or by email — I read everything.',
   'Если что-то на этой странице оказалось полезным — напишите мне, что именно сработало или понравилось больше всего. Я правда читаю эти сообщения, и они помогают мне понять, что делать дальше. Есть вопрос, идея, обратная связь или пожелание к следующему шагу? Напишите мне в DM или на почту — я читаю всё.'),
  ('>Live a little braver.</a>', '>Живи чуть смелее.</a>'),
 ],
 'it': [
  ('<title>Steal My Steps — Fulltime Masha</title>', '<title>Ruba i miei passi — Fulltime Masha</title>'),
  ('>About</a>', '>Chi sono</a>'), ('>Projects</a>', '>Progetti</a>'), ('>Club</a>', '>Club</a>'), ('>Media kit</a>', '>Media kit</a>'),
  ('FulltimeMasha · templates &amp; systems', 'FulltimeMasha · modelli e sistemi'),
  ('I use AI to get my life together and buy my <span style="font-style: italic; background: #FBF3C4; padding: 0 12px; border-radius: 12px">dream yacht</span>',
   'Uso l’AI per sistemare la mia vita e comprare <span style="font-style: italic; background: #FBF3C4; padding: 0 12px; border-radius: 12px">lo yacht dei miei sogni</span>'),
  ('content creator · mom · entrepreneur', 'content creator · mamma · imprenditrice'),
  ('>goals</span>', '>obiettivi</span>'), ('>small steps</span>', '>piccoli passi</span>'), ('>money under control</span>', '>finanze sotto controllo</span>'),
  ('Steal my <span style="font-style: italic">steps</span>', 'Ruba <span style="font-style: italic">i miei passi</span>'),
  ('I keep updating this page whenever I find something genuinely useful, so save it right away. Here I collect everything that has actually worked for me: prompts, tools, services, frameworks and step-by-step instructions. Just take them and repeat them yourself. Start with STEP 01 — everything else will build on it.',
   'Aggiorno questa pagina man mano che trovo qualcosa di veramente utile, quindi salvala subito. Qui raccolgo tutto ciò che ha funzionato per me nella pratica: prompt, strumenti, servizi, schemi e istruzioni passo passo. Puoi semplicemente prenderli e replicarli a casa tua. Inizia dal PASSO 01 — tutto il resto si costruirà su di lui.'),
  ('Every step is a card below. Tap a card and repeat it yourself.', 'Ogni passo è una scheda qui sotto. Clicca sulla scheda e replicalo a casa tua.'),
  ('>Step 01</span>', '>Passo 01</span>'), ('>Step 02</span>', '>Passo 02</span>'), ('>Step 03 · soon</span>', '>Passo 03 · presto</span>'),
  ('Let AI think like the <span style="font-style: italic">CEO</span> of your life', 'Fai pensare l’AI come il <span style="font-style: italic">CEO</span> della tua vita'),
  ('from mess to plan · free prompt · pdf inside', 'dal caos al piano · prompt gratuito · pdf dentro'),
  ('Discover your <span style="font-style: italic">perfect</span> side hustle', 'Scopri il tuo side hustle <span style="font-style: italic">perfetto</span>'),
  ('from mess — to a plan · free prompt · file inside', 'dal caos — a un piano · prompt gratuito · file dentro'),
  ('Coming <span style="font-style: italic">soon</span>', 'In <span style="font-style: italic">arrivo</span>'),
  ('a new step is in the making', 'un nuovo passo è in preparazione'),
  ('xx Masha · live a little bolder', 'xx Masha · vivi un po’ più coraggiosamente'),
  ('Thank you for <span style="font-style: italic">being here</span>', 'Grazie per essere <span style="font-style: italic">qui</span>'),
  ('If anything on this page turned out useful for you — write to me and tell me what exactly worked or what you liked most. I really do read those messages, and they help me understand what to do next. Have a question, an idea, feedback or a wish for the next step? Message me in DM or by email — I read everything.',
   'Se anche solo qualcosa in questa pagina ti è stato utile, scrivimi cosa ha funzionato o ti è piaciuto di più. Leggo davvero questi messaggi e mi aiutano a capire cosa vale la pena fare dopo. Hai una domanda, un’idea, un feedback o un desiderio per il prossimo passo? Scrivimi in DM o via email — leggo tutto.'),
  ('>Live a little braver.</a>', '>Vivi un po’ più coraggiosamente.</a>'),
 ],
}

MAPS = {'home': HOME, 'ugc': UGC, 'mediakit': MK, 'steps': STEPS}

def localize_links(html, slug, lang):
    p = f'/{lang}'
    html = html.replace('<html lang="en">', f'<html lang="{lang}">')
    html = html.replace('href="/"', f'href="{p}/"')
    html = html.replace('href="/#about"', f'href="{p}/#about"').replace('href="/#projects"', f'href="{p}/#projects"').replace('href="/#club"', f'href="{p}/#club"')
    html = html.replace('href="/ugc"', f'href="{p}/ugc"').replace('href="/mediakit"', f'href="{p}/mediakit"')
    if slug == 'steps':
        if lang == 'ru':
            html = html.replace('href="/step1"', 'href="/shag1"').replace('href="/step2"', 'href="/shag2"')
        else:
            html = html.replace('href="/step1"', 'href="/passo1"').replace('href="/step2"', 'href="/passo2"')
    return html

misses = []
def build():
    for slug, srcf in PAGES.items():
        src = open(os.path.join(ROOT, srcf), encoding='utf-8').read()
        # EN page: just add switcher
        en = add_switcher(src, slug, 'en')
        if en != src:
            open(os.path.join(ROOT, srcf), 'w', encoding='utf-8').write(en)
        for lang in ('ru', 'it'):
            html = re.sub(r'<span class="cap" style="display: inline-flex.*?</span>\n</header><!-- switcher-done -->', '</header>', src, flags=re.S)
            for a, b in MAPS[slug][lang]:
                if a in html:
                    html = html.replace(a, b)
                else:
                    misses.append((slug, lang, a[:70]))
            html = localize_links(html, slug, lang)
            html = add_switcher(html, slug, lang)
            outdir = os.path.join(ROOT, lang) if slug == 'home' else os.path.join(ROOT, lang, slug)
            os.makedirs(outdir, exist_ok=True)
            open(os.path.join(outdir, 'index.html'), 'w', encoding='utf-8').write(html)
    for m in misses:
        print('MISS:', m)
    print('done, misses:', len(misses))

if __name__ == '__main__':
    build()
