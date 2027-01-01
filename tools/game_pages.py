"""「은퇴한 마법소녀는 돈이 부족해」 게임 페이지 8개 언어 + sitemap.xml + llms.txt 생성.

본문은 tools/listing/*.md (스토어 등록정보와 같은 글)에서 읽습니다.
스토어 글을 바꾸면 여기 파일도 같이 바꾸고 build.py 를 다시 돌리세요.
"""
import datetime, html, json, pathlib, re, subprocess

import guides

ROOT = pathlib.Path(__file__).resolve().parent.parent
PKG = "com.kyeol.riftseal"
PLAY = f"https://play.google.com/store/apps/details?id={PKG}"
ALL = "한국어 · English · Bahasa Indonesia · 日本語 · 繁體中文 · 简体中文 · Español · Português"

# file, path, html lang, og locale, play hl
LANGS = {
 "ko": ("ko", "/riftseal/", "ko", "ko_KR", "ko", "한국어"),
 "en": ("en", "/riftseal/en/", "en", "en_US", "en", "English"),
 "id": ("id", "/riftseal/id/", "id", "id_ID", "id", "Bahasa Indonesia"),
 "ja": ("ja-JP", "/riftseal/ja/", "ja", "ja_JP", "ja", "日本語"),
 "zt": ("zh-TW", "/riftseal/zh-tw/", "zh-Hant", "zh_TW", "zh-TW", "繁體中文"),
 "zs": ("zh-CN", "/riftseal/zh-cn/", "zh-Hans", "zh_CN", "zh-CN", "简体中文"),
 "es": ("es-419", "/riftseal/es/", "es", "es_LA", "es-419", "Español"),
 "pt": ("pt-BR", "/riftseal/pt/", "pt-BR", "pt_BR", "pt-BR", "Português"),
}

T = {
 "ko": dict(
  short="은퇴한 마법소녀는 돈이 부족해", title="은퇴한 마법소녀는 돈이 부족해 — 방치형 타워디펜스 수집형 RPG",
  desc="마법소녀 50명을 모으는 도트 방치형 타워디펜스 RPG. 놓기만 하면 자동 전투, 꺼 둬도 오프라인 수익. 시작 선물 스카우트 80회, 강제 광고 없음. Google Play 무료.",
  facts=["마법소녀 50명", "인사카드 333장", "300스테이지", "마물·보스 126종", "8개 언어"],
  get="Google Play에서 받기", sub="무료 다운로드", about="게임 소개", note="안드로이드 전용입니다.",
  shots="게임 화면", feat="이런 게임이에요", faq="자주 묻는 질문", info="게임 정보", zoom="눌러서 크게 볼 수 있습니다.",
  alt=["방치형 타워디펜스 자동 전투 화면", "시작 선물 스카우트 80회 연출", "꺼 둬도 쌓이는 오프라인 생활비", "마법소녀 50명 편성과 소속 시너지", "매일 하는 일일 알바", "도트 스토리 사무소 일지"],
  spec=[("장르", "방치형 타워디펜스 · 수집형 RPG"), ("플랫폼", "Android (Google Play)"), ("가격", "무료 · 인앱 구매 있음"), ("개발 · 서비스", "결 (Kyeol)"), ("지원 언어", ALL), ("플레이 방식", "싱글 플레이 · 오프라인 진행"), ("광고", "보상형 광고만 (선택 시청)"), ("옛 이름", "균열봉인! 마법소녀")],
  q=[("어떤 게임인가요?", None),
     ("무료인가요? 광고를 꼭 봐야 하나요?", "무료로 받아서 끝까지 할 수 있습니다. 일부 유료 아이템(확률형 아이템 포함)을 팔지만 강제 광고는 없고, 추가 보상을 원할 때만 직접 눌러 봅니다."),
     ("인터넷 없이도 되나요?", "네. 혼자 하는 게임이라 오프라인에서도 전투와 성장이 진행되고, 게임을 꺼 둬도 생활비가 쌓입니다. 순위·광고 보상·결제·클라우드 저장에는 인터넷이 필요합니다."),
     ("시작하면 무엇을 받나요?", "첫 접속에 보석 1,500개와 스카우트 60회분을 받습니다. 보석까지 쓰면 모두 80회입니다."),
     ("전설은 언제 확정되나요?", "픽업 스카우트 100회 안에 전설이, 최대 200회 안에 픽업 소녀가 확정됩니다. 모든 확률은 게임 안 [상점 › 스카우트 › 확률 정보]에 공개합니다."),
     ("아이폰에서도 할 수 있나요?", "지금은 안드로이드(Google Play)에서만 할 수 있습니다.")],
  docs=[("/riftseal/privacy/", "개인정보처리방침"), ("/riftseal/delete/", "계정·데이터 삭제 요청"), ("/support/", "고객지원")]),
 "en": dict(
  short="Magical Girl Is Broke", title="Magical Girl Is Broke: Idle TD — Anime Pixel Idle Tower Defense RPG",
  desc="Free anime pixel idle tower defense RPG for Android. Collect 50 magical girls, auto battle, and earn offline. 80 free Scouts at the start, no forced ads.",
  facts=["50 magical girls", "333 Staff Cards", "300 stages", "126 monsters & bosses", "8 languages"],
  get="Get it on Google Play", sub="Free download", about="About the game", note="Android only.",
  shots="Screenshots", feat="What kind of game is it?", faq="FAQ", info="Game info", zoom="Tap to enlarge.",
  alt=["Idle tower defense auto battle", "80 free Scouts at the start", "Offline earnings while the game is closed", "50 magical girls and team synergy", "Daily gigs", "Pixel story: the Office Log"],
  spec=[("Genre", "Idle tower defense · Collection RPG"), ("Platform", "Android (Google Play)"), ("Price", "Free · in-app purchases"), ("Developer", "Kyeol (Korea)"), ("Languages", ALL), ("Mode", "Single-player · offline"), ("Ads", "Optional rewarded ads only"), ("Former title", "Rift Seal! Magical Girls")],
  q=[("What is Magical Girl Is Broke?", None),
     ("Is it free? Are there forced ads?", "It is free to play, with optional in-app purchases that include random items. There are no forced ads; you only watch one when you want the reward."),
     ("Can I play offline?", "Yes. It is a single-player game, so battles and growth run offline and funds pile up even while the game is closed. Rankings, ad rewards, purchases and cloud save need an internet connection."),
     ("What do I get at the start?", "1,500 Gems and 60 Scout Tickets on your first login, which adds up to 80 Scouts."),
     ("When is a Legend guaranteed?", "A Legend is guaranteed within 100 Pick-up Scouts, and the pick-up girl within 200 at most. All rates are listed in the game under [Shop › Scout › Rates]."),
     ("Is it on iPhone?", "Not at the moment. It is available on Android through Google Play.")],
  docs=[("/riftseal/privacy/", "Privacy policy"), ("/riftseal/delete/", "Delete account and data"), ("mailto:support@kyeol.win", "Contact")]),
 "id": dict(
  short="Gadis Sihir Bokek", title="Gadis Sihir Bokek: Idle TD — Game Idle Tower Defense Anime Pixel",
  desc="Game idle tower defense anime pixel gratis di Android. Kumpulkan 50 gadis sihir, auto battle, dan cuan tetap masuk saat offline. 80x gacha gratis di awal, tanpa iklan paksa.",
  facts=["50 gadis sihir", "333 Kartu Staf", "300 stage", "126 monster & bos", "8 bahasa"],
  get="Download di Google Play", sub="Gratis", about="Tentang game", note="Khusus Android.",
  shots="Tampilan game", feat="Game seperti apa ini?", faq="Pertanyaan umum", info="Info game", zoom="Ketuk untuk memperbesar.",
  alt=["Auto battle idle tower defense", "80x Rekrut gratis di awal", "Dana masuk saat offline", "50 gadis sihir dan sinergi tim", "Kerja Harian", "Cerita pixel: Jurnal Kantor"],
  spec=[("Genre", "Idle tower defense · RPG koleksi"), ("Platform", "Android (Google Play)"), ("Harga", "Gratis · ada pembelian dalam aplikasi"), ("Pengembang", "Kyeol (Korea)"), ("Bahasa", ALL), ("Mode", "Single-player · offline"), ("Iklan", "Hanya iklan berhadiah, opsional"), ("Nama lama", "Rift Seal! Magical Girls")],
  q=[("Apa itu Gadis Sihir Bokek?", None),
     ("Apakah gratis? Ada iklan paksa?", "Gratis dimainkan, dengan pembelian opsional dalam aplikasi (termasuk item acak). Tidak ada iklan paksa; iklan hanya ditonton kalau kamu mau hadiahnya."),
     ("Bisa dimainkan offline?", "Bisa. Ini game single-player, jadi pertarungan berjalan offline dan dana tetap bertambah saat game ditutup. Peringkat, hadiah iklan, pembelian, dan simpan cloud butuh internet."),
     ("Dapat apa saat mulai?", "1.500 Permata dan 60 Tiket Rekrut saat login pertama, total 80 kali Rekrut."),
     ("Kapan Legenda terjamin?", "Legenda terjamin dalam 100 Rekrut Rate Up, dan gadis Rate Up paling lambat 200 kali. Semua peluang ada di dalam game [Toko › Rekrut › Peluang]."),
     ("Ada di iPhone?", "Untuk saat ini hanya di Android lewat Google Play.")],
  docs=[("/riftseal/privacy/", "Kebijakan privasi"), ("/riftseal/delete/", "Hapus akun dan data"), ("mailto:support@kyeol.win", "Kontak")]),
 "ja": dict(
  short="引退した魔法少女はお金が足りない", title="引退した魔法少女はお金が足りない — 放置系タワーディフェンスRPG",
  desc="魔法少女50人を集めるドット絵の放置系タワーディフェンスRPG。配置するだけのオートバトル、閉じていても貯まるオフライン報酬。スタート特典スカウト80回、強制広告なし。Android無料。",
  facts=["魔法少女50人", "人事カード333枚", "300ステージ", "魔物・ボス126種", "8言語"],
  get="Google Playで入手", sub="無料ダウンロード", about="ゲーム紹介", note="Android専用です。",
  shots="ゲーム画面", feat="こんなゲームです", faq="よくある質問", info="ゲーム情報", zoom="タップで拡大できます。",
  alt=["放置タワーディフェンスのオートバトル", "スタート特典スカウト80回", "閉じていても貯まるオフライン報酬", "魔法少女50人と所属シナジー", "デイリーバイト", "ドットストーリーの事務所日誌"],
  spec=[("ジャンル", "放置系タワーディフェンス・収集RPG"), ("対応機種", "Android (Google Play)"), ("価格", "無料・アプリ内課金あり"), ("開発・運営", "Kyeol（韓国）"), ("対応言語", ALL), ("プレイ形式", "シングルプレイ・オフライン"), ("広告", "任意の報酬型広告のみ"), ("旧タイトル", "Rift Seal! Magical Girls")],
  q=[("どんなゲームですか？", None),
     ("無料ですか？強制広告はありますか？", "基本プレイ無料で、一部有料アイテム（ランダムアイテムを含む）があります。強制広告はなく、報酬が欲しいときだけ自分でタップして視聴します。"),
     ("オフラインで遊べますか？", "はい。シングルプレイなのでオフラインでも戦闘と育成が進み、アプリを閉じていても生活費が貯まります。ランキング・広告報酬・課金・クラウド保存には通信が必要です。"),
     ("スタート時に何がもらえますか？", "初回ログインで宝石1,500個とスカウト券60枚、合計スカウト80回分です。"),
     ("伝説はいつ確定しますか？", "ピックアップスカウト100回以内に伝説、最大200回以内にピックアップ少女が確定します。確率はゲーム内［ショップ › スカウト › 確率情報］ですべて公開しています。"),
     ("iPhoneで遊べますか？", "現在はAndroid（Google Play）のみです。")],
  docs=[("/riftseal/privacy/", "プライバシーポリシー"), ("/riftseal/delete/", "アカウント・データの削除"), ("mailto:support@kyeol.win", "お問い合わせ")]),
 "zt": dict(
  short="退休魔法少女缺錢中", title="退休魔法少女缺錢中：放置塔防 — 像素風抽卡收集RPG",
  desc="收集50位魔法少女的像素放置塔防RPG。布陣就自動戰鬥，關掉遊戲也有離線收益。開局送招募80次，無強制廣告。Android 免費下載。",
  facts=["魔法少女50位", "人事卡333張", "300個關卡", "魔物・首領126種", "8種語言"],
  get="前往 Google Play 下載", sub="免費下載", about="遊戲介紹", note="目前僅支援 Android。",
  shots="遊戲畫面", feat="這是什麼樣的遊戲", faq="常見問題", info="遊戲資訊", zoom="點一下可放大。",
  alt=["放置塔防自動戰鬥畫面", "開局送招募80次", "關掉遊戲也有離線收益", "50位魔法少女與團體加成", "每日打工", "像素故事事務所日誌"],
  spec=[("類型", "放置塔防・收集RPG"), ("平台", "Android (Google Play)"), ("價格", "免費・含應用程式內購"), ("開發・營運", "Kyeol（韓國）"), ("支援語言", ALL), ("遊玩方式", "單機・可離線"), ("廣告", "僅有自選的獎勵廣告"), ("舊名稱", "Rift Seal! Magical Girls")],
  q=[("這是什麼遊戲？", None),
     ("免費嗎？有強制廣告嗎？", "可免費遊玩，遊戲內提供部分付費道具（包含機率型道具）。沒有強制廣告，想要獎勵時才自己點擊觀看。"),
     ("可以離線玩嗎？", "可以。這是單機遊戲，離線也能戰鬥與成長，關掉遊戲生活費也會累積。排行、廣告獎勵、購買與雲端存檔需要網路。"),
     ("開局會拿到什麼？", "首次登入送寶石1,500顆與招募券60張，合計可招募80次。"),
     ("傳說什麼時候保底？", "UP招募100次內必得傳說，最多200次內必得UP少女。所有機率都公開在遊戲內［商店 › 招募 › 機率資訊］。"),
     ("iPhone 可以玩嗎？", "目前只在 Android（Google Play）提供。")],
  docs=[("/riftseal/privacy/", "隱私權政策"), ("/riftseal/delete/", "刪除帳號與資料"), ("mailto:support@kyeol.win", "聯絡我們")]),
 "zs": dict(
  short="退休魔法少女缺钱中", title="退休魔法少女缺钱中：放置塔防 — 像素风抽卡收集RPG",
  desc="收集50位魔法少女的像素放置塔防RPG。布阵就自动战斗，关掉游戏也有离线收益。开局送招募80次，无强制广告。Android 免费下载。",
  facts=["魔法少女50位", "人事卡333张", "300个关卡", "魔物・BOSS126种", "8种语言"],
  get="前往 Google Play 下载", sub="免费下载", about="游戏介绍", note="目前仅支持 Android。",
  shots="游戏画面", feat="这是什么样的游戏", faq="常见问题", info="游戏信息", zoom="点一下可放大。",
  alt=["放置塔防自动战斗画面", "开局送招募80次", "关掉游戏也有离线收益", "50位魔法少女与小队加成", "每日打工", "像素故事事务所日志"],
  spec=[("类型", "放置塔防・收集RPG"), ("平台", "Android (Google Play)"), ("价格", "免费・含应用内购买"), ("开发・运营", "Kyeol（韩国）"), ("支持语言", ALL), ("游玩方式", "单机・可离线"), ("广告", "仅有自选的奖励广告"), ("旧名称", "Rift Seal! Magical Girls")],
  q=[("这是什么游戏？", None),
     ("免费吗？有强制广告吗？", "可免费游玩，游戏内提供部分付费道具（包含随机道具）。没有强制广告，想要奖励时才自己点击观看。"),
     ("可以离线玩吗？", "可以。这是单机游戏，离线也能战斗与成长，关掉游戏生活费也会累积。排行、广告奖励、购买与云端存档需要网络。"),
     ("开局会拿到什么？", "首次登录送宝石1,500颗与招募券60张，合计可招募80次。"),
     ("传说什么时候保底？", "UP招募100次内必得传说，最多200次内必得UP少女。所有概率都公开在游戏内［商店 › 招募 › 概率说明］。"),
     ("iPhone 可以玩吗？", "目前只在 Android（Google Play）提供。")],
  docs=[("/riftseal/privacy/", "隐私政策"), ("/riftseal/delete/", "删除账号与数据"), ("mailto:support@kyeol.win", "联系我们")]),
 "es": dict(
  short="Chica Mágica Quebrada", title="Chica Mágica Quebrada: Idle TD — RPG idle de tower defense anime en pixel",
  desc="RPG idle de tower defense anime en pixel art, gratis en Android. Recluta 50 chicas mágicas, batalla automática y ganancias offline. 80 reclutamientos gratis al empezar, sin anuncios forzados.",
  facts=["50 chicas mágicas", "333 fichas", "300 etapas", "126 monstruos y jefes", "8 idiomas"],
  get="Descárgalo en Google Play", sub="Gratis", about="Sobre el juego", note="Solo para Android.",
  shots="Capturas", feat="¿Qué tipo de juego es?", faq="Preguntas frecuentes", info="Información del juego", zoom="Toca para ampliar.",
  alt=["Batalla automática de tower defense idle", "80 reclutamientos gratis al empezar", "Ganancias offline con el juego cerrado", "50 chicas mágicas y sinergia de equipo", "Trabajos diarios", "Historia en pixel art: la Bitácora de la Oficina"],
  spec=[("Género", "Tower defense idle · RPG de colección"), ("Plataforma", "Android (Google Play)"), ("Precio", "Gratis · compras en la app"), ("Desarrollador", "Kyeol (Corea)"), ("Idiomas", ALL), ("Modo", "Un jugador · sin conexión"), ("Anuncios", "Solo con recompensa y opcionales"), ("Nombre anterior", "Rift Seal! Magical Girls")],
  q=[("¿Qué es Chica Mágica Quebrada?", None),
     ("¿Es gratis? ¿Tiene anuncios forzados?", "Es gratis para jugar, con compras opcionales dentro de la app (incluye objetos aleatorios). No hay anuncios forzados: solo ves uno cuando quieres la recompensa."),
     ("¿Se puede jugar sin conexión?", "Sí. Es un juego para un jugador: las batallas avanzan sin conexión y los fondos se acumulan aunque cierres el juego. El ranking, las recompensas por anuncios, las compras y el guardado en la nube necesitan internet."),
     ("¿Qué recibo al empezar?", "1,500 gemas y 60 boletos en tu primer inicio: 80 reclutamientos en total."),
     ("¿Cuándo se garantiza una Leyenda?", "Una Leyenda está garantizada en 100 reclutamientos destacados y la chica destacada en 200 como máximo. Todas las probabilidades están en el juego [Tienda › Reclutar › Prob.]."),
     ("¿Está en iPhone?", "Por ahora solo en Android, a través de Google Play.")],
  docs=[("/riftseal/privacy/", "Política de privacidad"), ("/riftseal/delete/", "Eliminar cuenta y datos"), ("mailto:support@kyeol.win", "Contacto")]),
 "pt": dict(
  short="Garota Mágica Falida", title="Garota Mágica Falida: Idle TD — RPG idle de tower defense anime em pixel",
  desc="RPG idle de tower defense anime em pixel art, grátis no Android. Recrute 50 garotas mágicas, batalha automática e ganhos offline. 80 recrutamentos grátis no início, sem anúncios forçados.",
  facts=["50 garotas mágicas", "333 fichas", "300 fases", "126 monstros e chefes", "8 idiomas"],
  get="Baixar no Google Play", sub="Grátis", about="Sobre o jogo", note="Só para Android.",
  shots="Imagens do jogo", feat="Que tipo de jogo é?", faq="Perguntas frequentes", info="Informações do jogo", zoom="Toque para ampliar.",
  alt=["Batalha automática de tower defense idle", "80 recrutamentos grátis no início", "Ganhos offline com o jogo fechado", "50 garotas mágicas e sinergia de equipe", "Bicos Diários", "História em pixel art: o Diário do Escritório"],
  spec=[("Gênero", "Tower defense idle · RPG de coleção"), ("Plataforma", "Android (Google Play)"), ("Preço", "Grátis · compras no app"), ("Desenvolvedor", "Kyeol (Coreia)"), ("Idiomas", ALL), ("Modo", "Um jogador · offline"), ("Anúncios", "Só com recompensa e opcionais"), ("Nome anterior", "Rift Seal! Magical Girls")],
  q=[("O que é Garota Mágica Falida?", None),
     ("É grátis? Tem anúncio forçado?", "É grátis para jogar, com compras opcionais no app (incluindo itens aleatórios). Não há anúncios forçados: você só assiste quando quer a recompensa."),
     ("Dá para jogar offline?", "Sim. É um jogo para um jogador: as batalhas avançam offline e a grana se acumula mesmo com o jogo fechado. Ranking, recompensas de anúncio, compras e salvamento na nuvem precisam de internet."),
     ("O que eu ganho no começo?", "1.500 gemas e 60 tickets no primeiro acesso: 80 recrutamentos no total."),
     ("Quando a Lenda é garantida?", "Uma Lenda é garantida em até 100 recrutamentos destaque, e a garota destaque em até 200. Todas as chances estão no jogo [Loja › Recrutar › Taxas]."),
     ("Tem para iPhone?", "Por enquanto só no Android, pelo Google Play.")],
  docs=[("/riftseal/privacy/", "Política de privacidade"), ("/riftseal/delete/", "Excluir conta e dados"), ("mailto:support@kyeol.win", "Contato")]),
}

SHOTS = ["02", "01", "04", "05", "06", "08"]
E = html.escape


def listing(name):
    s = (ROOT / "tools" / "listing" / f"{name}.md").read_text(encoding="utf-8")
    sec = [x.split("\n", 1) for x in re.split(r"^## ", s, flags=re.M)[1:]]
    app, _, full = (x[1].strip() for x in sec[:3])
    intro = full.split("\n\n", 1)[0].strip()
    story = [p for p in full.split("■")[0].split("\n\n")[1:] if p.strip() and not p.strip().startswith("★")]
    feats = []
    for b in full.split("■")[1:]:
        ls = [l.strip() for l in b.split("※")[0].strip().splitlines() if l.strip()]
        feats.append((ls[0], [l.lstrip("·・ ").strip() for l in ls[1:]]))
    foot = [l.strip("※ ").strip() for l in full.splitlines() if l.startswith("※")][0]
    return app, intro, "\n".join(story).strip().splitlines(), feats, foot


def play(hl):
    return f"{PLAY}&hl={hl}&referrer=utm_source%3Dhomepage%26utm_medium%3Dweb"


def alternates(site):
    out = [f'<link rel="alternate" hreflang="{v[2]}" href="{site}{v[1]}">' for v in LANGS.values()]
    return "\n".join(out + [f'<link rel="alternate" hreflang="x-default" href="{site}/riftseal/en/">'])


def page(k, site):
    f, path, lang, loc, hl, _ = LANGS[k]
    t = T[k]
    app, intro, story, feats, foot = listing(f)
    qa = [(q, a or intro) for q, a in t["q"]]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": ["VideoGame", "MobileApplication"], "@id": f"{site}/riftseal/#game", "name": app,
         "alternateName": sorted({T[x]["short"] for x in T} - {t["short"]}) + ["Rift Seal! Magical Girls", "균열봉인! 마법소녀"],
         "description": t["desc"], "url": site + path, "image": f"{site}/img/og-mg-{f}.jpg",
         "screenshot": [f"{site}/img/mg-{f}-{s}.webp" for s in SHOTS],
         "genre": ["Idle", "Tower Defense", "Collection RPG"], "applicationCategory": "GameApplication",
         "operatingSystem": "ANDROID", "gamePlatform": "Android", "playMode": "SinglePlayer",
         "inLanguage": [v[2] for v in LANGS.values()], "installUrl": PLAY, "sameAs": [PLAY],
         "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "publisher": {"@id": f"{site}/#org"}, "author": {"@id": f"{site}/#org"}},
        {"@type": "Organization", "@id": f"{site}/#org", "name": "Kyeol", "alternateName": "결", "url": site + "/",
         "email": "support@kyeol.win", "sameAs": ["https://www.youtube.com/@kyeolgames"]},
        {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}]}
    if k == "ko":
        ld["@graph"].append(guides.VIDEO_LD)
    video = (f'<section class="sec" style="padding-top:0"><div class="wrap rv">{guides.VIDEO}</div></section>\n' if k == "ko" else "")
    guide = ("" if k != "ko" else '<section class="sec" id="guide" style="padding-top:40px"><div class="wrap"><div class="sec-hd rv"><div><span class="eyebrow">Guide</span><h2 class="h-lg" style="margin-top:14px">공략과 도감</h2></div></div><div class="gd" style="max-width:none"><ul class="hub g2 rv">'
             + "".join(f'<li><a href="{u}"><strong>{E(n)}</strong><span>{E(d)}</span></a></li>' for u, n, d in guides.links()[1:7]) + '</ul><p class="more rv">' + "".join(f'<a href="{u}">{E(n)}</a>' for u, n, _ in guides.links()[:1] + guides.links()[7:]) + "</p></div></div></section>\n")
    extra = ((guides.CSS + "\n" if k == "ko" else "") + alternates(site) + f'\n<meta property="og:locale" content="{loc}">\n<script type="application/ld+json">'
             + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    meta = dict(title=f'{t["title"]} | 결 Kyeol', desc=t["desc"], path=path, og=f"/img/og-mg-{f}.jpg", theme_color="#1b1430",
                head=extra, lang=lang, nav="/#games", body="t-rift", out=path.strip("/") + "/index.html")
    li = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
    sw = "".join(f'<a href="{v[1]}" hreflang="{v[2]}" lang="{v[2]}"' + (' aria-current="page"' if x == k else "") + f">{v[5]}</a>" for x, v in LANGS.items())
    body = f"""<section class="g-hero">
  <div class="wrap">
    <div>
      <span class="eyebrow rv">Idle Tower Defense · Anime · Pixel</span>
      <div class="g-title rv" style="margin-top:20px">
        <img class="icon" src="/img/mg-icon.webp" width="256" height="256" alt="{E(t['short'])}">
        <h1 class="h-md">{E(app)}</h1>
      </div>
      <p class="lead rv">{E(intro)}</p>
      <ul class="g-facts rv">{li(t['facts'])}</ul>
      <div class="store-row rv">
        <a class="btn solid" href="{E(play(hl))}" rel="noopener">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.1 2.6a1 1 0 0 0-.4.8v17.2c0 .3.1.6.4.8l9.5-9.4L4.1 2.6Zm10.6 8.3 2.7-2.7L6.2 1.8l8.5 9.1Zm0 2.2-8.5 9.1 11.2-6.4-2.7-2.7Zm6-2.2-2.4-1.4-3 2.5 3 2.5 2.4-1.4a1.3 1.3 0 0 0 0-2.2Z"/></svg>
          <span class="stack"><span class="sub">{E(t['sub'])}</span>{E(t['get'])}</span>
        </a>
        <a class="btn" href="#features">{E(t['about'])}</a>
      </div>
      <p class="note rv">{E(t['note'])}</p>
      <nav class="langs rv" aria-label="Language">{sw}</nav>
    </div>
    <div class="key rv"><img src="/img/mg-{f}-key.webp" width="1024" height="500" alt="{E(app)}"></div>
  </div>
</section>

{video}<section class="sec" style="padding-top:40px">
  <div class="wrap">
    <div class="sec-hd rv"><div><span class="eyebrow">Screenshots</span><h2 class="h-lg" style="margin-top:14px">{E(t['shots'])}</h2></div>
      <p class="lead" style="margin:0;max-width:360px">{E(t['zoom'])}</p></div>
    <div class="shots rv">
      {"".join(f'<figure><button data-zoom="/img/mg-{f}-{s}.webp" aria-label="{E(a)}"><img src="/img/mg-{f}-{s}.webp" width="720" height="1280" alt="{E(t["short"])} — {E(a)}" loading="lazy"></button><figcaption>{E(a)}</figcaption></figure>' for s, a in zip(SHOTS, t['alt']))}
    </div>
  </div>
</section>

<section class="sec" id="features" style="padding-top:40px">
  <div class="wrap">
    <div class="sec-hd rv"><div><span class="eyebrow">Features</span><h2 class="h-lg" style="margin-top:14px">{E(t['feat'])}</h2></div></div>
    <div class="story rv">{"".join(f"<p>{E(p)}</p>" for p in story)}</div>
    <div class="feats">
      {"".join(f'<div class="feat rv"><h3>{E(h)}</h3><ul>{li(b)}</ul></div>' for h, b in feats)}
    </div>
  </div>
</section>

{guide}<section class="sec" id="faq" style="padding-top:40px">
  <div class="wrap">
    <div class="sec-hd rv"><div><span class="eyebrow">FAQ</span><h2 class="h-lg" style="margin-top:14px">{E(t['faq'])}</h2></div></div>
    <div class="faq rv">{"".join(f'<details{" open" if i == 0 else ""}><summary>{E(q)}</summary><div><p>{E(a)}</p></div></details>' for i, (q, a) in enumerate(qa))}</div>
  </div>
</section>

<section class="sec" style="padding-top:40px">
  <div class="wrap">
    <div class="sec-hd rv"><div><span class="eyebrow">Info</span><h2 class="h-lg" style="margin-top:14px">{E(t['info'])}</h2></div></div>
    <dl class="spec rv">{"".join(f"<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>" for a, b in t['spec'])}</dl>
    <p class="note rv">{E(foot)}</p>
    <div class="doclinks rv" style="margin-top:40px">{"".join(f'<a href="{u}">{E(n)}</a>' for u, n in t['docs'])}</div>
  </div>
</section>
"""
    return meta, body


def lastmod(src):
    """해당 페이지 원본의 마지막 커밋 날짜 (커밋 전이면 오늘)."""
    try:
        if subprocess.run(["git", "status", "--porcelain", "--", *src], cwd=ROOT, capture_output=True, text=True).stdout.strip():
            raise ValueError
        d = subprocess.run(["git", "log", "-1", "--format=%cs", "--", *src], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        return d or datetime.date.today().isoformat()
    except Exception:
        return datetime.date.today().isoformat()


def sitemap(site):
    P = "tools/pages/"
    plain = [("/", [P + "index.html"]), ("/dopamine-smith/", [P + "dopamine-smith.html"]), ("/support/", [P + "support.html"]),
             ("/riftseal/privacy/", ["site/riftseal/privacy/index.html"]), ("/riftseal/delete/", ["site/riftseal/delete/index.html"]),
             ("/privacy/", [P + "privacy.html"]), ("/terms/", [P + "terms.html"]), ("/youth/", [P + "youth.html"])]
    alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{v[2]}" href="{site}{v[1]}"/>' for v in LANGS.values())
    alt += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{site}/riftseal/en/"/>'
    gm = lastmod(["tools/game_pages.py", "tools/listing"])
    rows = [f"  <url><loc>{site}{p}</loc><lastmod>{lastmod(s)}</lastmod></url>" for p, s in plain]
    rows[1:1] = [f"  <url><loc>{site}{v[1]}</loc><lastmod>{gm}</lastmod>{alt}\n  </url>" for v in LANGS.values()]
    gd = lastmod(["tools/guides.py", "tools/game_data.json"])
    rows += [f"  <url><loc>{site}{u}</loc><lastmod>{gd}</lastmod></url>" for u, _, _ in guides.links()]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(rows) + "\n</urlset>\n")


def llms(site):
    ko, en = listing("ko"), listing("en")
    qa = lambda k, i: "\n".join(f"- **{q}** {a or i}" for q, a in T[k]["q"])
    guide = "\n".join(f"- [{n}]({site}{u})" + (f": {d}" if d else "") for u, n, d in guides.links())
    pages = "\n".join(f"- [{listing(v[0])[0]}]({site}{v[1]}): {v[5]}" for v in LANGS.values())
    return f"""# Kyeol (결)

> Kyeol is an indie game studio in Seoul, Korea. Its mobile game "Magical Girl Is Broke: Idle TD" (Korean title: 은퇴한 마법소녀는 돈이 부족해) is a free anime pixel idle tower defense RPG for Android.

## Magical Girl Is Broke: Idle TD
{en[1]}

- Google Play: {PLAY}
- Package: {PKG}
- Genre: idle tower defense, gacha collection RPG, pixel art, anime style, AFK, offline single-player
- Price: free to play, optional in-app purchases (including random items), no forced ads
- Former title: Rift Seal! Magical Girls (균열봉인! 마법소녀)

### FAQ
{qa('en', en[1])}

## 은퇴한 마법소녀는 돈이 부족해
{ko[1]}

### 자주 묻는 질문
{qa('ko', ko[1])}

## Game pages by language
{pages}

## 공략과 도감 (Korean guides, written by the developer from game data)
{guide}

## Other
- [Studio home]({site}/): 결(Kyeol) 소개와 소식
- [도파민 스미스]({site}/dopamine-smith/): 개발 중인 대장장이 방치형 RPG
- [Support]({site}/support/): support@kyeol.win
- [Privacy policy]({site}/riftseal/privacy/)
"""
