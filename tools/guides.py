"""게임 공략·도감·업데이트·프레스 키트 페이지 생성 (한국어 · 프레스 키트는 영어 포함).

숫자는 모두 tools/game_data.json(게임 데이터 1.5.4에서 뽑음)에서 읽습니다.
게임 수치가 바뀌면 game_data.json 을 새로 만들고 build.py 를 다시 돌리세요.
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "tools" / "game_data.json").read_text(encoding="utf-8"))
E = html.escape
NAME = "은퇴한 마법소녀는 돈이 부족해"
DATE = "2027-01-01"
PLAY = "https://play.google.com/store/apps/details?id=com.kyeol.riftseal&hl=ko&referrer=utm_source%3Dhomepage%26utm_medium%3Dguide"
GRADES = ["수습", "신입", "주임", "대리", "과장", "차장", "부장", "전설"]
WEAK = ["불", "물", "바람", "땅", "빛", "어둠"]   # 스테이지 1부터 6칸마다 반복(300스테이지 전부 확인)
N = lambda v: f"{v:g}"


def table(head, rows, cap=""):
    c = f"<caption>{E(cap)}</caption>" if cap else ""
    return ('<div class="tw"><table>' + c + "<thead><tr>" + "".join(f'<th scope="col">{E(str(h))}</th>' for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def by(role, attr=None):
    return [g for g in D["girls"] if g["role"] == role and (attr is None or g["attr"] == attr)]


def names(gs):
    return ", ".join(E(g["name"]) for g in gs)


def start():
    op = [o for o in D["open"] if o[1] <= 24]
    op.sort(key=lambda o: o[1])
    b = f"""<p class="lead2">첫 10회 스카우트에서 과장 등급 이상이 1장 확정됩니다. 그 소녀를 먼저 놓고, 사무소 연수와 인사카드를 올리면서 21스테이지의 6번째 자리까지 가는 것이 첫 목표입니다.</p>
<h2>1. 시작 선물은 아끼지 않아도 됩니다</h2>
<p>처음 접속하면 보석 1,500개와 스카우트 60회분을 받습니다. 보석까지 쓰면 모두 80회입니다. 초반에는 소녀 수가 곧 전투력이라 바로 쓰는 편이 빠릅니다.</p>
<p>특히 계정의 <strong>처음 10회 안에는 과장 등급 이상이 반드시 1장</strong> 나옵니다. 과장은 필살기를 쓸 수 있는 가장 낮은 등급이라, 이 카드 하나로 초반 보스가 눈에 띄게 쉬워집니다.</p>
<h2>2. 자리는 5개에서 시작합니다</h2>
{table(["자리", "열리는 스테이지"], [[f"{a}번째", "처음부터" if s == 1 else f"{s}스테이지"] for a, s in D["slots"]])}
<p>6번째 자리가 열리는 21스테이지가 첫 고비를 넘는 지점입니다. 그 전까지는 소녀 5명에게 투자를 모으세요.</p>
<h2>3. 기능이 열리는 순서</h2>
{table(["스테이지", "기능", "무엇을 하나요"], [[s, E(n), E(d)] for n, s, _, d in op])}
<h2>4. 첫날 할 일 순서</h2>
<ol>
<li>스카우트한 소녀 중 등급이 높은 소녀로 자리를 채웁니다. [자동 배치]를 눌러도 됩니다.</li>
<li>생활비가 모일 때마다 <strong>사무소 연수</strong>를 올립니다. 모든 소녀에게 적용되기 때문에 나중에 소녀를 바꿔도 손해가 없습니다.</li>
<li>같은 카드가 겹치면 <strong>인사카드</strong>에서 레벨을 올립니다. 초반 레벨은 카드 1장이면 됩니다.</li>
<li><strong>오늘의 의뢰</strong> 6개를 끝냅니다. 2개를 끝내면 스카우트권 30장, 6개를 모두 끝내면 보석 300개를 더 받습니다.</li>
<li>11스테이지 뒤에는 <strong>생활비 입금</strong>을 받아 갑니다. 꺼 둔 동안 쌓이는 시간은 첫날 8시간이고, 하루에 2시간씩 늘어 최대 24시간이 됩니다.</li>
</ol>
<h2>5. 7일 출석은 챙기세요</h2>
<p>6일차와 7일차에 픽업 스카우트를 합쳐 15회분 받고, 7일차에는 상점에서 팔지 않는 의상 「눈꽃 코트」를 받습니다. 14일 입문 여정을 다 마치면 픽업 스카우트 100회분이 더 모여, 결제 없이도 픽업 전설 1명이 확정됩니다.</p>"""
    return dict(slug="guide/start", nav="초반 공략", title=f"초반 공략: 첫날 30분에 할 일 — {NAME}",
                h1="초반 공략: 첫날 30분에 할 일", desc="방치형 타워디펜스 「은퇴한 마법소녀는 돈이 부족해」 초반 공략. 시작 선물 80회 쓰는 법, 자리 해금 스테이지, 기능이 열리는 순서, 첫날 할 일.",
                body=b, faq=[("시작 선물 스카우트는 아껴야 하나요?", "아니요. 처음 10회 안에 과장 등급 이상이 1장 확정되고, 초반에는 소녀 수가 곧 전투력이라 바로 쓰는 편이 빠릅니다. 픽업 스카우트는 2일차(68스테이지)에 따로 열립니다."),
                             ("초반에 생활비는 어디에 쓰나요?", "사무소 연수를 먼저 올리세요. 모든 소녀에게 적용되어 소녀를 바꿔도 남습니다."),
                             ("게임을 꺼 두면 얼마나 쌓이나요?", "첫날은 8시간치까지 쌓이고 하루에 2시간씩 늘어 최대 24시간치까지 쌓입니다.")])


def deploy():
    sup = table(["이름", "속성", "효과"], [[E(g["name"]), g["attr"], E(g["eff"])] for g in by("지원")])
    att = table(["속성", "단일 공격", "광역 공격"], [[a, names(by("단일", a)) or "-", names(by("광역", a)) or "-"] for a in WEAK])
    slow = [g for g in D["girls"] if "감속" in g["eff"]]
    b = f"""<p class="lead2">자리 9개 기준으로 <strong>광역 5명, 단일 3명, 지원 1명</strong>이 가장 안정적입니다. 보스에서 막힐 때만 단일 공격과 약점 속성 위주로 바꾸면 됩니다.</p>
<h2>왜 5 · 3 · 1인가요</h2>
<p>마물이 길에 너무 많이 쌓이면 실패합니다. 그래서 평소에는 여럿을 한 번에 맞히는 광역 공격이 필요하고, 보스는 한 마리라 단일 공격이 필요합니다.</p>
<p>2026년 11월 개발 중에 계정 3종으로 배치만 바꿔 189판을 비교했습니다. 승패가 갈린 21판에서 광역 위주 배치는 보스를 한 번도 못 잡았고, 5 · 3 · 1 배치는 18번, 보스 전용 배치(지원 1명에 보스 피해가 큰 순서)는 21번 모두 잡았습니다. 지금 게임의 [자동 배치]가 이 결과를 따릅니다.</p>
<p class="note2">개발사가 직접 한 실험이고 감속 소녀가 없는 계정이었습니다. 가진 소녀에 따라 결과는 달라질 수 있습니다.</p>
<h2>지원 소녀 11명</h2>
<p>지원 소녀는 직접 때리지 않고 다른 소녀를 강하게 합니다. 5자리에 1명이면 충분합니다. '주변'은 옆자리에만 적용되므로 가장 센 소녀 옆에 두세요.</p>
{sup}
<h2>속성별 공격 소녀</h2>
{att}
<h2>감속 소녀를 1명 섞으세요</h2>
<p>마물이 느려지면 같은 시간에 더 많이 때릴 수 있습니다. 감속이 가장 강한 소녀는 {names([g for g in slow if "45%" in g["eff"]])}(45%)이고, {names([g for g in slow if "35%" in g["eff"]])}(35%)가 그다음입니다.</p>
<h2>같은 소속은 언제 모으나요</h2>
<p>평소 전투에서는 소속보다 등급과 역할이 중요합니다. 같은 소속이 꼭 필요한 곳은 <strong>소속 알바</strong>입니다. 정해진 소속의 소녀를 2~4명 놓아야 보스의 갑옷이 깨집니다.</p>
<h2>무과금이라면</h2>
<ul>
<li>등급이 높은 소녀가 우선입니다. 등급이 같을 때 역할과 속성을 봅니다.</li>
<li>여섯 속성에서 쓸 만한 공격 소녀를 1명씩 키워 두면 보스 약점에 맞춰 바꿀 수 있습니다.</li>
<li>보스 도전 때만 배치를 바꾸고, 잡은 뒤에는 평소 배치로 돌아오세요. 실험에서 보스 전용 배치는 평소 마물을 24% 적게 잡았습니다.</li>
</ul>"""
    return dict(slug="guide/deploy", nav="배치 · 조합", title=f"무과금 배치와 조합 추천 — {NAME}", h1="무과금 배치와 조합 추천",
                desc="마법소녀 50명을 단일·광역·지원으로 나눈 배치 공략. 자리 9개 기준 광역 5, 단일 3, 지원 1 추천과 189판 비교 결과, 속성별·감속 소녀 목록.",
                body=b, faq=[("자동 배치만 써도 되나요?", "평소에는 충분합니다. 자동 배치는 광역 5, 단일 3, 지원 1 비율을 따릅니다. 보스에서 막히면 약점 속성 소녀로 바꿔 보세요."),
                             ("지원 소녀는 몇 명이 좋나요?", "자리 5개당 1명이면 충분합니다. 지원 소녀는 직접 피해를 주지 않습니다."),
                             ("전체 효과와 주변 효과는 무엇이 다른가요?", "전체 효과는 판 위의 모든 소녀에게, 주변 효과는 옆자리 소녀에게만 적용됩니다.")])


def boss():
    def nth(i):
        return ", ".join(str(i + 1 + 6 * k) for k in range(5)) + " …"
    w = table(["보스 약점", "스테이지", "단일 공격 추천"], [[a, nth(i), names(by("단일", a)) or "-"] for i, a in enumerate(WEAK)])
    wall = table(["스테이지", "보스 체력", "약점", "표시 권장 전력"], [[s, f"평소의 {N(m)}배", a, f"{p:,}"] for s, m, p, a in D["walls"]])
    b = f"""<p class="lead2">보스 약점은 <strong>불 → 물 → 바람 → 땅 → 빛 → 어둠</strong> 순서로 6스테이지마다 반복됩니다. 약점 속성 소녀는 보스에게 1.5배 피해를 줍니다.</p>
<h2>보스 약점표</h2>
{w}
<p>스테이지 번호를 6으로 나눈 나머지로 바로 알 수 있습니다. 나머지가 1이면 불, 2면 물, 3이면 바람, 4면 땅, 5면 빛, 0이면 어둠입니다. 300스테이지까지 모두 같은 규칙입니다.</p>
<h2>유난히 단단한 보스</h2>
<p>아래 스테이지의 보스는 앞뒤 스테이지보다 체력이 많습니다. 여기서 막히는 것은 정상이니, 한 번에 뚫으려 하기보다 하루쯤 키우고 다시 도전하세요.</p>
{wall}
<h2>막혔을 때 순서</h2>
<ol>
<li><strong>약점부터 확인합니다.</strong> 보스 도전에 실패하면 뜨는 띠에서 [약점 소녀로 배치]를 누르면 바로 바뀝니다.</li>
<li><strong>남은 체력을 봅니다.</strong> 20% 아래라면 연수와 카드 레벨 몇 번으로 넘길 수 있습니다.</li>
<li><strong>시간도 확인합니다.</strong> 보스는 60초 안에 잡아야 합니다. 필살기가 차 있을 때 도전하면 유리합니다.</li>
<li><strong>그래도 안 되면 꺼 두세요.</strong> 생활비가 쌓이는 동안 쉬는 것도 이 게임의 진행 방식입니다.</li>
</ol>
<h2>15~17스테이지에서 처음 막혔다면</h2>
<p>초반에 가장 많이 멈추는 구간입니다. 15는 바람, 16은 땅, 17은 빛이 약점입니다. 사무소 연수를 올리고, 겹친 카드를 모두 레벨 업에 썼는지 확인하세요. 24스테이지부터는 마도구를 만들어 한 번 더 강해질 수 있습니다.</p>"""
    return dict(slug="guide/boss", nav="보스 약점표", title=f"보스 약점표와 막히는 스테이지 공략 — {NAME}", h1="보스 약점표와 막히는 스테이지 공략",
                desc="300스테이지 보스 약점 규칙(불·물·바람·땅·빛·어둠 6칸 반복)과 50·70·100·200스테이지처럼 단단한 보스 목록, 막혔을 때 할 일.",
                body=b, faq=[("보스 약점은 어떻게 알 수 있나요?", "스테이지 번호를 6으로 나눈 나머지로 알 수 있습니다. 1 불, 2 물, 3 바람, 4 땅, 5 빛, 0 어둠이고 약점 속성은 1.5배 피해를 줍니다."),
                             ("70스테이지 보스가 너무 단단해요.", "70스테이지 보스는 평소보다 체력이 1.6배 많습니다. 약점은 땅 속성입니다. 70스테이지부터 열리는 생활비 알바로 재료를 모은 뒤 다시 도전하세요."),
                             ("보스는 몇 초 안에 잡아야 하나요?", "60초입니다.")])


def scout():
    r = table(["스카우트 레벨"] + [g + " %" for g in GRADES] + ["다음"], [[x[0]] + [N(v) for v in x[1:9]] + [f"{x[9]:,}회" if x[9] else "최고"] for x in D["rec"]],
              "일반 스카우트 등급 확률 (1.5.4 기준)")
    b = f"""<p class="lead2">전설은 확률보다 확정으로 얻는 등급입니다. <strong>픽업 스카우트는 100회 안에 전설 확정, 최대 200회 안에 픽업 소녀 확정</strong>이고, 일반 스카우트는 800회 안에 전설이 확정됩니다.</p>
<h2>등급 확률표</h2>
{r}
<p>스카우트할수록 레벨이 올라 좋은 등급의 확률이 높아집니다. 전설은 6레벨부터 확률로도 나오지만 최고 레벨에서도 0.05%입니다. 확률로 기대하기보다 확정 횟수를 세는 편이 맞습니다.</p>
<p class="note2">이사 등급은 스카우트에서 나오지 않습니다. 게임이 업데이트되면 수치가 바뀔 수 있으니, 가장 정확한 값은 게임 안 [상점 › 스카우트 › 확률 정보]에서 확인하세요.</p>
<h2>확정 규칙</h2>
<ul>
<li><strong>처음 10회:</strong> 과장 등급 이상 1장 확정(계정당 한 번)</li>
<li><strong>일반 스카우트:</strong> 800회 안에 전설 확정</li>
<li><strong>픽업 스카우트:</strong> 100회 안에 전설 확정. 그 전설이 픽업 소녀가 아니면 <strong>다음 전설은 픽업 소녀로 확정</strong>됩니다. 이 보장은 다음 픽업으로 이어집니다.</li>
<li>픽업은 2주마다 바뀌고, 2일차에 68스테이지를 넘으면 열립니다.</li>
</ul>
<h2>전설이 있는 소녀 11명</h2>
<p>{", ".join(D["pick"])}. 소속마다 1명씩이고, 픽업도 이 11명이 차례로 나옵니다.</p>
<h2>결제 없이 픽업 전설을 얻는 방법</h2>
<p>7일 출석에서 15회분, 14일 입문 여정에서 100회분의 픽업 스카우트를 받습니다. 합쳐서 115회분이라 2주를 채우면 픽업 전설 1명이 확정됩니다.</p>"""
    return dict(slug="guide/scout", nav="스카우트 확률", title=f"스카우트 확률과 전설 확정 횟수 — {NAME}", h1="스카우트 확률과 전설 확정 횟수",
                desc="은퇴한 마법소녀는 돈이 부족해 가챠 확률표. 픽업 100회 전설 확정, 200회 픽업 소녀 확정, 일반 800회 확정, 결제 없이 픽업 115회분 받는 법.",
                body=b, faq=[("전설은 몇 번 만에 확정되나요?", "픽업 스카우트는 100회, 일반 스카우트는 800회 안에 확정됩니다. 픽업 소녀는 최대 200회 안에 확정됩니다."),
                             ("무과금도 전설을 얻을 수 있나요?", "네. 7일 출석과 14일 입문 여정을 다 마치면 픽업 스카우트를 115회분 받아 픽업 전설 1명이 확정됩니다."),
                             ("확률은 어디에서 확인하나요?", "게임 안 [상점 › 스카우트 › 확률 정보]에 등급별·카드별 확률이 모두 나옵니다.")])


def girls():
    secs = ""
    for t in D["teams"]:
        cards = "".join(f'<li id="{g["id"]}"><img src="/img/girls/{g["id"]}.webp" width="160" height="160" loading="lazy" alt="{E(g["name"])} — {E(t["name"])} 마법소녀 도트"><div><h3>{E(g["name"])}</h3><p class="ty"><span>{g["attr"]}</span><span>{g["role"]}</span></p><p>{E(g["skill"])}{" · " + E(g["eff"]) if g["eff"] else ""}</p><p class="ult">필살기 「{E(g["ult"])}」</p></div></li>'
                        for g in D["girls"] if g["team"] == t["id"])
        secs += f'<h2>{E(t["name"])}</h2><p>{E(t["desc"])}</p><ul class="gl">{cards}</ul>'
    b = f"""<p class="lead2">은퇴한 뒤 각자 부업을 하며 사는 마법소녀 50명입니다. 11개 소속, 6개 속성으로 나뉘고 단일 공격 {len(by("단일"))}명, 광역 공격 {len(by("광역"))}명, 지원 {len(by("지원"))}명입니다.</p>
<p>필살기는 과장 등급 카드부터 쓸 수 있습니다. 배치 방법은 <a href="/riftseal/guide/deploy/">배치와 조합 추천</a>을 보세요.</p>
{secs}"""
    return dict(slug="girls", nav="마법소녀 도감", title=f"마법소녀 50명 도감 (속성·역할·필살기) — {NAME}", h1="마법소녀 50명 도감",
                desc="은퇴한 마법소녀는 돈이 부족해 캐릭터 50명 전체 목록. 11개 소속별 속성, 단일·광역·지원 역할, 기본 기술 효과와 필살기 이름, 도트 그림.",
                body=b, faq=[])


def noads():
    tot = sum(a[1] for a in D["ads"])
    b = f"""<p class="lead2">방치형 게임의 광고는 크게 두 종류입니다. 화면을 막고 저절로 뜨는 <strong>강제 광고</strong>와, 보상을 받고 싶을 때 직접 누르는 <strong>보상형 광고</strong>입니다. 설치하기 전에 구별하는 방법을 정리했습니다.</p>
<p class="note2">이 글은 방치형 게임을 만드는 결(Kyeol)이 썼습니다. 예로 드는 게임은 저희 게임이며, 다른 게임의 순위를 매기지 않습니다.</p>
<h2>설치 전에 확인하는 방법</h2>
<ol>
<li><strong>스토어의 '광고 포함' 표시만으로는 모릅니다.</strong> 보상형 광고만 있어도 똑같이 표시됩니다.</li>
<li><strong>최근 리뷰를 '광고'로 검색하세요.</strong> "스테이지가 끝날 때마다 광고가 나온다"는 리뷰가 있으면 강제 광고입니다.</li>
<li><strong>'광고 제거' 상품의 설명을 읽으세요.</strong> 무엇을 없애 주는지 보면 어떤 광고가 있는지 알 수 있습니다.</li>
<li><strong>광고를 안 봤을 때의 차이를 확인하세요.</strong> 강제는 아니어도 광고 보상이 너무 크면 사실상 꼭 봐야 합니다.</li>
</ol>
<h2>예: {NAME}</h2>
<p>저절로 뜨는 전면 광고와 배너 광고가 없습니다. 광고는 아래 여섯 곳에서 직접 누를 때만 나옵니다. 모두 합쳐 하루 최대 {tot}회입니다.</p>
{table(["보상", "하루 최대", "내용"], [[E(n), f"{c}회", E(d)] for n, c, d in D["ads"]])}
<p>솔직히 말하면 광고를 보는 편이 더 빨리 자랍니다. 대신 보지 않아도 전투와 성장, 이야기는 모두 진행할 수 있습니다. 광고 영상 없이 바로 보상을 받는 유료 상품도 있습니다.</p>
<h2>인터넷이 없을 때</h2>
<p>전투와 성장은 인터넷 없이도 진행됩니다. 순위, 광고 보상, 결제, 클라우드 저장에는 인터넷이 필요합니다.</p>"""
    return dict(slug="guide/no-forced-ads", nav="강제 광고 확인법", title="강제 광고 없는 방치형 게임, 설치 전에 확인하는 법 | 결 Kyeol", h1="강제 광고 없는 방치형 게임, 설치 전에 확인하는 법",
                desc="방치형·키우기 게임의 강제 광고와 보상형 광고를 구별하는 4가지 방법. 스토어 표시, 리뷰, 광고 제거 상품으로 확인하세요. 방치형 게임 개발사가 썼습니다.",
                body=b, faq=[("'광고 포함' 표시가 있으면 강제 광고가 나오나요?", "꼭 그렇지는 않습니다. 직접 누르는 보상형 광고만 있어도 같은 표시가 붙습니다. 최근 리뷰를 함께 확인하세요."),
                             (f"{NAME}에는 강제 광고가 있나요?", f"없습니다. 보상을 원할 때 직접 누르는 광고만 있고 하루 최대 {tot}회입니다.")])


def devlog():
    b = f"""<p class="lead2">「{NAME}」는 마법소녀물에서 잘 다루지 않는 질문에서 시작합니다. 세계를 구한 다음, 월세는 누가 내나요?</p>
<h2>세계는 구했는데 통장은 못 구했다</h2>
<p>주인공 한별은 10년 전 하늘이 갈라진 밤을 봉인한 마법소녀입니다. 그런데 마법소녀에게는 연금도 경력 인정도 없습니다. 남은 것은 반지하 월세와 변신 스틱 할부 34개월입니다. 여러분은 돈 관리를 못 하는 대표 대신 사무소를 맡은 실장입니다.</p>
<p>방치형 게임의 '자리를 비워도 쌓이는 돈'을 이 설정과 맞췄습니다. 게임을 꺼 둔 동안 들어온 의뢰비로 할부를 갚고, 반지하에서 시작한 사무소가 조금씩 커집니다.</p>
<h2>이름이 바뀐 이유</h2>
<p>처음 이름은 「균열봉인! 마법소녀」였습니다. 이야기의 재미는 봉인보다 생활고에 있어서, 제목만 읽어도 어떤 게임인지 알 수 있게 지금 이름으로 바꿨습니다. 소환은 스카우트, 골드는 생활비, 카드 등급은 수습부터 전설까지의 직급이 됐습니다.</p>
<h2>보스에서 억울하게 막히지 않도록</h2>
<p>개발하면서 '강한 소녀를 놓았는데 왜 지는가'를 자주 확인했습니다. 계정 3종으로 배치만 바꿔 가며 189판을 비교했더니, 예전 [자동 배치]는 승패가 갈린 21판에서 보스를 한 번도 잡지 못했습니다. 비율을 고친 뒤에는 18판을 잡았습니다. 자세한 내용은 <a href="/riftseal/guide/deploy/">배치 공략</a>에 있습니다.</p>
<h2>첫 10분을 다시 만든 12월</h2>
<p>12월에는 처음 켠 분이 헤매지 않게 하는 데 시간을 가장 많이 썼습니다. 첫 전투를 짧게 줄이고, 첫 10회 스카우트에 과장 등급을 확정으로 넣고, 연수와 오늘의 의뢰처럼 바로 쓸 기능을 앞으로 당겼습니다. 바뀐 내용은 <a href="/riftseal/updates/">업데이트 기록</a>에 모아 두었습니다.</p>
<h2>의견을 기다립니다</h2>
<p>막힌 스테이지, 어색한 번역, 이해가 안 되는 화면을 알려 주시면 다음 업데이트에 참고하겠습니다. <a href="mailto:{{EMAIL}}">{{EMAIL}}</a>로 보내 주세요.</p>"""
    return dict(slug="guide/devlog", nav="개발 일지", title=f"개발 일지: 세계를 구한 마법소녀의 월세 — {NAME}", h1="개발 일지: 세계를 구한 마법소녀의 월세",
                desc="인디 게임 스튜디오 결(Kyeol)이 방치형 타워디펜스 「은퇴한 마법소녀는 돈이 부족해」를 만든 이야기. 설정, 이름을 바꾼 이유, 배치 실험과 첫 10분 개편.",
                body=b, faq=[])


UPD = [("1.5.4", "2027-01-01", ["유럽 이용자를 위한 광고·분석 동의 화면 추가", "안드로이드 7 기기에서 알림 예약 오류 수정"]),
       ("1.5.3", "2026-12-31", ["광고를 받을 수 없는 기기에서는 광고 버튼을 숨기고, 받는 중에는 흐리게 표시"]),
       ("1.5.1", "2026-12-30", ["마도구 제작 결과 화면 개선: 오른 전력과 새 등급을 바로 표시", "마도구 부위 숙련 추가"]),
       ("1.5.0", "2026-12-30", ["첫 10분 개편: 사무소 연수 2, 오늘의 의뢰 6, 인사카드 8, 생활비 입금 11스테이지로 앞당김", "글자와 제목을 읽기 쉽게 정리"]),
       ("1.4.3", "2026-12-29", ["첫 보스가 남기는 선물 상자와 첫 자동 배치 추가"]),
       ("1.4.2", "2026-12-29", ["앱을 끌 때 드물게 오류가 나던 문제 수정", "첫 전투에서 화면을 두드리면 별 공격"]),
       ("1.4.0", "2026-12-28", ["첫 3분 개편: 10년 전 전투로 시작, 첫 10회 스카우트에 과장 등급 이상 확정"]),
       ("1.3.9", "2026-12-27", ["처음 켤 때 기다리는 시간 단축"]),
       ("1.3.7", "2026-12-26", ["한국어가 아닌 기기에서 첫 실행이 멈추던 문제 수정"]),
       ("1.3.5", "2026-12-24", ["시작 선물이 스카우트 80회분으로 늘어남", "마물이 넘쳐 실패한 뒤 다음 도전이 쉬워지도록 완화"]),
       ("1.3.4", "2026-12-18", ["메인 화면 정리, 새 글꼴 적용"]),
       ("1.3.0", "2026-12-05", ["마법소녀 50명의 도트 그림 전면 교체, 보스 28종 새 그림", "할부 장부 추가, 실패 화면에서 지금 할 일 안내"])]


def updates():
    b = '<p class="lead2">버전별로 달라진 점을 모았습니다. 날짜는 출시용으로 만든 날이라 스토어에 보이는 날과 하루쯤 다를 수 있습니다.</p>' + "".join(
        f'<h2 id="v{v.replace(".", "-")}">{v} <small><time datetime="{d}">{d.replace("-", ".")}</time></small></h2><ul>' + "".join(f"<li>{E(x)}</li>" for x in xs) + "</ul>" for v, d, xs in UPD)
    return dict(slug="updates", nav="업데이트 기록", title=f"업데이트 기록 — {NAME}", h1="업데이트 기록",
                desc="은퇴한 마법소녀는 돈이 부족해 버전별 변경 내용. 최신 1.5.4 유럽 동의 화면, 1.5.0 첫 10분 개편, 1.3.0 마법소녀 50명 그림 교체.", body=b, faq=[])


def press():
    b = f"""<p class="lead2">기사, 영상, 추천 글에 자유롭게 쓸 수 있는 자료입니다. 이미지는 게임 소개 목적이면 따로 허락받지 않아도 됩니다.</p>
<h2>한 줄 소개</h2>
<p>세계를 구했지만 월세가 밀린 은퇴 마법소녀의 사무소를 키우는 도트 방치형 타워디펜스.</p>
<h2>기본 정보</h2>
{table(["항목", "내용"], [["이름", E(NAME) + ": 방치형 타워디펜스"], ["영어 이름", "Magical Girl Is Broke: Idle TD"], ["장르", "방치형 타워디펜스 · 수집형 RPG"], ["플랫폼", "Android (Google Play)"], ["가격", "무료 · 인앱 구매(확률형 아이템 포함)"], ["광고", "직접 눌러 보는 보상형만"], ["언어", "한국어 · 영어 · 인도네시아어 · 일본어 · 중국어 번체/간체 · 스페인어 · 포르투갈어"], ["분량", "마법소녀 50명 · 300스테이지 · 마물과 보스 126종"], ["개발 · 서비스", "결(Kyeol), 서울"], ["스토어", '<a href="https://play.google.com/store/apps/details?id=com.kyeol.riftseal">Google Play</a>'], ["문의", '<a href="mailto:{EMAIL}">{EMAIL}</a>']])}
<h2>이미지</h2>
<div class="pk"><a href="/img/og-mg-ko.jpg"><img src="/img/og-mg-ko.jpg" alt="대표 그림 한국어" loading="lazy"></a><a href="/img/og-mg-en.jpg"><img src="/img/og-mg-en.jpg" alt="대표 그림 영어" loading="lazy"></a>{"".join(f'<a href="/img/mg-ko-{s}.webp"><img src="/img/mg-ko-{s}.webp" alt="게임 화면 {s}" loading="lazy"></a>' for s in ("01", "02", "04", "05", "06", "08"))}</div>
<p>마법소녀 50명의 개별 그림은 <a href="/riftseal/girls/">도감</a>에 있습니다.</p>
<h2>영상</h2>
{{VIDEO}}
<h2 lang="en">English</h2>
<p lang="en">Magical Girl Is Broke: Idle TD is a free pixel-art idle tower defense RPG for Android. Ten years after saving the world, a retired magical girl has no pension, overdue rent and 34 months left on her transformation stick, so she opens a monster-sealing office. Collect 50 magical girls, place them on the board and let the battle run itself. Developed and published by Kyeol, an indie studio in Seoul, Korea. All images on this page may be used in articles and videos about the game.</p>"""
    return dict(slug="press", nav="소개 자료", title=f"소개 자료(프레스 키트) — {NAME} / Magical Girl Is Broke", h1="소개 자료 (Press kit)",
                desc="은퇴한 마법소녀는 돈이 부족해(Magical Girl Is Broke) 프레스 키트. 한 줄 소개, 기본 정보, 대표 그림, 스크린샷, 영상, 영어 소개문.", body=b, faq=[])


VIDEO = """<video class="gv" controls muted playsinline preload="none" poster="/img/mg-play-poster.webp" width="1280" height="720" aria-label="게임 플레이 영상"><source src="/img/mg-play-ko.mp4" type="video/mp4"></video>"""
VIDEO_LD = {"@type": "VideoObject", "name": f"{NAME} 플레이 영상", "description": "마법소녀를 배치하면 전투가 자동으로 진행되는 방치형 타워디펜스 플레이 화면.",
            "thumbnailUrl": "https://kyeol.win/img/mg-play-poster.webp", "contentUrl": "https://kyeol.win/img/mg-play-ko.mp4", "uploadDate": "2027-01-01T18:00:00+09:00", "duration": "PT12S"}

ALL = [start, deploy, boss, scout, girls, noads, devlog, updates, press]
CSS = '<link rel="stylesheet" href="/assets/guide.css">'


def pages(site):
    gs = [f() for f in ALL]
    hub = dict(slug="guide", nav="공략 모음", title=f"공략 모음 — {NAME}", h1="공략 모음",
               desc="방치형 타워디펜스 「은퇴한 마법소녀는 돈이 부족해」 공식 공략. 초반 진행, 무과금 배치, 보스 약점표, 스카우트 확률, 마법소녀 50명 도감.",
               body='<p class="lead2">개발사가 게임 데이터를 보고 직접 쓴 공략입니다. 1.5.4 버전 기준입니다.</p><ul class="hub">' + "".join(
                   f'<li><a href="/riftseal/{g["slug"]}/"><strong>{E(g["h1"])}</strong><span>{E(g["desc"])}</span></a></li>' for g in gs) + "</ul>", faq=[])
    for g in [hub] + gs:
        url = f"{site}/riftseal/{g['slug']}/"
        crumbs = [("결 Kyeol", site + "/"), (NAME, site + "/riftseal/")]
        if g is not hub:
            crumbs.append(("공략 모음", site + "/riftseal/guide/"))
        crumbs.append((g["h1"], url))
        graph = [{"@type": "CollectionPage" if g is hub else "Article", "headline": g["h1"], "name": g["h1"], "description": g["desc"], "inLanguage": "ko", "url": url, "mainEntityOfPage": url,
                  "image": site + "/img/og-mg-ko.jpg", "datePublished": DATE, "dateModified": DATE, "author": {"@type": "Organization", "@id": site + "/#org", "name": "결 Kyeol", "url": site + "/"},
                  "publisher": {"@id": site + "/#org"}, "about": {"@id": site + "/riftseal/#game"}},
                 {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}]
        if g["faq"]:
            graph.append({"@type": "FAQPage", "inLanguage": "ko", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]})
        if "{VIDEO}" in g["body"]:
            graph.append(VIDEO_LD)
        faq = ('<h2>자주 묻는 질문</h2><div class="faq">' + "".join(f"<details><summary>{E(q)}</summary><div><p>{E(a)}</p></div></details>" for q, a in g["faq"]) + "</div>") if g["faq"] else ""
        more = "" if g is hub else '<h2>다른 글</h2><p class="more">' + "".join(f'<a href="/riftseal/{x["slug"]}/">{E(x["nav"])}</a>' for x in gs if x is not g) + "</p>"
        cr = '<nav class="crumb" aria-label="현재 위치">' + " › ".join(f'<a href="{u.replace(site, "")}">{E(n)}</a>' for n, u in crumbs[:-1]) + "</nav>"
        body = f"""<article class="doc gd">
  {cr}
  <h1>{E(g['h1'])}</h1>
  <p class="meta">결(Kyeol) 개발팀 · <time datetime="{DATE}">{DATE.replace('-', '.')}</time> · 게임 버전 {D['ver']} 기준</p>
  {g['body'].replace('{VIDEO}', VIDEO)}
  {faq}
  <p class="cta"><a class="btn solid" href="{E(PLAY)}" rel="noopener">Google Play에서 무료로 받기</a><a class="btn" href="/riftseal/">게임 소개 보기</a></p>
  {more}
</article>
"""
        yield dict(out=f"riftseal/{g['slug']}/index.html", path=f"/riftseal/{g['slug']}/", nav="/#games", title=g["title"], desc=g["desc"], og="/img/og-mg-ko.jpg", body="t-rift", theme_color="#1b1430",
                   head=CSS + '\n<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/") + "</script>"), body


def links():
    gs = [f() for f in ALL]
    return [("/riftseal/guide/", "공략 모음", "")] + [(f"/riftseal/{g['slug']}/", g["h1"], g["desc"]) for g in gs]
