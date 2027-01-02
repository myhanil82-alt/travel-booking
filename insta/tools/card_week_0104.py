# 2027-01-04 주 카드뉴스: 상담실 #04 겨울방학(1/5), #05 설 연휴(1/7), #06 5/17 크루즈 취소료(1/9) — 모두 아침 8시 단독
# card_01_example.py 와 같은 디자인. 실행: python3 card_week_1221.py  (작업폴더 = 이 파일 위치 기준)
import asyncio, os, shutil
from playwright.async_api import async_playwright
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WORK = os.environ.get("CARD_WORK", "/tmp/cards")
os.makedirs(WORK, exist_ok=True)
for f in os.listdir(f"{HERE}/fonts"): shutil.copy(f"{HERE}/fonts/{f}", WORK)
for f in os.listdir(f"{ROOT}/assets"): shutil.copy(f"{ROOT}/assets/{f}", WORK)

CSS = """
@font-face{font-family:N;src:url(NotoSansKR-Regular.otf);font-weight:400}
@font-face{font-family:N;src:url(NotoSansKR-Bold.otf);font-weight:700}
@font-face{font-family:N;src:url(NotoSansKR-Black.otf);font-weight:900}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:N;background:#F6F1E8;color:#1F2A44;position:relative;overflow:hidden;letter-spacing:-0.02em}
.hd{position:absolute;top:56px;left:72px;right:72px;display:flex;justify-content:space-between;font-size:26px;font-weight:700;color:#1F2A44}
.hd span:last-child{color:#9A8F7E;font-weight:400}
.ph{position:absolute;top:130px;left:72px;right:72px;height:600px;border-radius:28px;background-size:cover;background-position:center}
.num{position:absolute;left:72px;font-size:120px;font-weight:900;color:#E2674A;line-height:1}
.tt{position:absolute;left:72px;right:72px;font-size:62px;font-weight:900;line-height:1.25}
.bd{position:absolute;left:72px;right:72px;font-size:36px;line-height:1.65;color:#3a4358}
.bd b{color:#1F2A44;background:linear-gradient(transparent 62%,#F7C9B9 62%)}
.ft{position:absolute;bottom:52px;left:72px;right:72px;display:flex;justify-content:space-between;font-size:24px;color:#9A8F7E}
"""

def make(series, total):
    def page(body, n):
        return f"<html><head><style>{CSS}</style></head><body><div class=hd><span>이실장의 여행 상담실</span><span>{series}</span></div>{body}<div class=ft><span>@knowtip_lee</span><span>{n} / {total}</span></div></body></html>"
    def tip(n, num, title, text, img=None):
        if img:
            b = f"<div class=ph style=\"background-image:url({img})\"></div><div class=num style='top:770px'>{num}</div><div class=tt style='top:900px'>{title}</div><div class=bd style='top:1000px'>{text}</div>"
        else:
            b = f"<div class=num style='top:250px;font-size:200px'>{num}</div><div class=tt style='top:500px;font-size:72px'>{title}</div><div class=bd style='top:720px;font-size:40px'>{text}</div>"
        return page(b, n)
    def end(q, s, box, n):
        return f"""<html><head><style>{CSS}
.q{{position:absolute;left:72px;right:72px;top:200px;font-size:76px;font-weight:900;line-height:1.25}}
.s{{position:absolute;left:72px;right:72px;top:430px;font-size:36px;line-height:1.6;color:#3a4358}}
.card{{position:absolute;left:72px;right:72px;top:640px;background:#1F2A44;border-radius:32px;padding:56px 56px;color:#fff}}
.card .n{{font-size:30px;color:#C9C2B4}}
.card .p{{font-size:68px;font-weight:900;margin:14px 0 30px;letter-spacing:0.01em}}
.pill{{display:inline-block;background:#FEE500;color:#191919;font-size:32px;font-weight:700;padding:16px 34px;border-radius:50px}}
.bad{{position:absolute;left:72px;right:72px;top:1105px;border:3px solid #E2674A;color:#E2674A;border-radius:20px;padding:22px 30px;font-size:30px;font-weight:700;line-height:1.5}}
</style></head><body><div class=hd><span>이실장의 여행 상담실</span><span>{series}</span></div>
<div class=q>{q}</div><div class=s>{s}</div>
<div class=card><div class=n>여행컨설턴트 이실장</div><div class=p>010-2485-5689</div><span class=pill>카톡 상담은 프로필 링크에서</span></div>
<div class=bad>{box}</div>
<div class=ft><span>@knowtip_lee</span><span>{n} / {total}</span></div></body></html>"""
    return page, tip, end

# ---------- #04 겨울방학 해외여행 (실장님 요청 2027-01-02) ----------
page, tip, end = make("#04", 7)
cover04w = f"""<html><head><style>{CSS}
body{{background:#1F2A44}}
.row{{position:absolute;left:72px;right:72px;top:170px;display:flex;gap:16px}}
.bx{{flex:1;border-radius:28px;padding:36px 30px;height:360px}}
.bx .a{{font-size:30px;font-weight:700}}
.bx .b{{font-size:92px;font-weight:900;line-height:1.15;margin-top:18px}}
.bx .c{{font-size:28px;margin-top:8px}}
.k{{background:#2C3857;color:#C9C2B4}} .e{{background:#E2674A;color:#fff}}
.tag{{position:absolute;left:72px;top:640px;background:#E2674A;color:#fff;font-size:30px;font-weight:700;padding:10px 24px;border-radius:40px}}
.big{{position:absolute;left:72px;right:60px;top:730px;color:#fff;font-size:88px;font-weight:900;line-height:1.2}}
.sub{{position:absolute;left:72px;top:1030px;color:#E9E2D4;font-size:34px;line-height:1.5}}
.ft2{{position:absolute;bottom:52px;left:72px;color:#B9B2A4;font-size:24px}}
</style></head><body>
<div class=row><div class="bx k"><div class=a>어린이집·유치원</div><div class=b>일주일</div><div class=c>안팎</div></div>
<div class="bx e"><div class=a>초등·중학생</div><div class=b>두 달</div><div class=c>넘는 곳도</div></div></div>
<div class=tag>이실장의 여행 상담실 #04</div>
<div class=big>겨울방학 해외여행,<br>아이 나이 따라 달라요</div>
<div class=sub>방학 길이별로 날짜 잡는 법 5가지</div>
<div class=ft2>여행컨설턴트 이실장 · @knowtip_lee</div></body></html>"""
p04w = [cover04w,
 tip(2, "01", "어린이집·유치원은<br>날짜가 먼저예요", "방학이 <b>보통 일주일 안팎</b>이라<br>그 안에 다녀와야 해요.<br>엄마 아빠 휴가랑 겹치는 날부터 정하고<br>여행지는 그다음에 고르세요.<br><br>짧은 방학엔 <b>비행 4~5시간 안쪽</b>이 편해요."),
 tip(3, "02", "초등·중학생은<br>골라 갈 수 있어요", "방학이 길어서 <b>두 달이 넘는 학교</b>도 있어요.<br>학교마다 다르니 방학 날짜부터 확인하세요.<br><br>날짜를 골라 갈 수 있다는 게 제일 큰 장점이에요.<br>사람 몰리는 날만 피해도 요금이 달라져요."),
 tip(4, "03", "설 연휴는<br>피할 수 있으면 피하세요", "올해 설 연휴는 <b>2월 6일(토)~9일(화)</b>.<br>이때는 온 가족이 다 움직여서<br>요금이 제일 비싸고 자리도 먼저 나가요.<br><br>방학이 긴 아이라면 <b>연휴 앞뒤 평일</b>로<br>옮겨 보세요. 같이 비교해 드릴게요."),
 tip(5, "04", "따뜻한 곳이냐<br>눈 보는 곳이냐", "겨울엔 두 갈래예요.<br><b>물놀이하는 동남아</b>(베트남·태국·필리핀)냐,<br><b>눈 구경하는 일본</b>이냐.<br><br>아이가 어리면 이동이 짧고<br>호텔에서 쉬는 시간이 많은 일정이 좋아요."),
 tip(6, "05", "아이 여권<br>날짜 꼭 보세요", "어린이 여권은 <b>유효기간이 5년</b>이라 금방 끝나요.<br>남은 기간이 6개월이 안 되면<br>못 들어가는 나라가 있어요.<br><br>엄마나 아빠 한 분만 데리고 가면<br>나라에 따라 서류가 더 필요할 수 있어요.<br><b>출발 전 꼭 확인</b>하세요."),
 end("아이 나이와<br>방학 날짜만 알려 주세요", "방학 기간, 아이 나이, 인원만 말씀해 주시면<br>날짜 맞는 상품으로 골라 드려요.", "설 연휴(2/6~2/9)를 피하면 요금과 자리가 훨씬 나아요", 7),
]

# ---------- #05 설 연휴 (12/24 #02 다시 쓰기, 날짜는 2027 월력요항으로 다시 확인: 2/6~2/9) ----------
page, tip, end = make("#05", 7)
days = [("5", "금", ""), ("6", "토", "on"), ("7", "일", "on"), ("8", "월", "on"), ("9", "화", "on"), ("10", "수", "")]
cal = "".join(f"<div class='d {c}'><div class=w>{w}</div><div class=n>{n}</div>{'<div class=s>설날</div>' if n=='7' else ('<div class=s>대체휴일</div>' if n=='9' else '')}</div>" for n, w, c in days)
cover04 = f"""<html><head><style>{CSS}
body{{background:#1F2A44}}
.mo{{position:absolute;left:72px;top:150px;color:#C9C2B4;font-size:34px;font-weight:700}}
.cal{{position:absolute;left:72px;right:72px;top:210px;display:flex;gap:14px}}
.d{{flex:1;height:300px;border-radius:24px;background:#2C3857;color:#8D96AD;text-align:center;padding-top:34px}}
.d .w{{font-size:30px;font-weight:700}}
.d .n{{font-size:96px;font-weight:900;line-height:1.25}}
.d .s{{font-size:24px;font-weight:700}}
.d.on{{background:#E2674A;color:#fff}}
.tag{{position:absolute;left:72px;top:640px;background:#E2674A;color:#fff;font-size:30px;font-weight:700;padding:10px 24px;border-radius:40px}}
.big{{position:absolute;left:72px;right:60px;top:730px;color:#fff;font-size:88px;font-weight:900;line-height:1.2}}
.sub{{position:absolute;left:72px;top:1030px;color:#E9E2D4;font-size:34px;line-height:1.5}}
.ft2{{position:absolute;bottom:52px;left:72px;color:#B9B2A4;font-size:24px}}
</style></head><body>
<div class=mo>2027년 2월</div><div class=cal>{cal}</div>
<div class=tag>이실장의 여행 상담실 #05</div>
<div class=big>설 연휴 나흘,<br>해외 갈까 말까?</div>
<div class=sub>연휴까지 한 달, 지금 정하면 좋은 이유 5가지</div>
<div class=ft2>여행컨설턴트 이실장 · @knowtip_lee</div></body></html>"""
p04 = [cover04,
 tip(2, "01", "2월 6일(토)부터<br>9일(화)까지 쉬어요", "설날이 일요일이라 <b>화요일이 대체휴일</b>이에요.<br>쉬는 날만 나흘이고,<br>금요일 하루 연차를 내면 닷새가 돼요.<br><br>회사 휴가는 지금 미리 말해 두세요."),
 tip(3, "02", "늦을수록 비싸고,<br>자리도 마감돼요", "연휴엔 다들 <b>같은 날 떠나고 같은 날</b> 와요.<br>늦을수록 요금은 올라가고,<br>원하는 날짜는 <b>자리가 다 마감</b>돼요.<br><br>어디 갈지 몰라도 괜찮아요.<br>날짜랑 인원만 먼저 정해 두세요."),
 tip(4, "03", "나흘이면 가까운 나라로", "일본, 대만, 베트남처럼 <b>비행 2~5시간</b><br>거리면 나흘로도 넉넉해요.<br>이동이 짧아야 부모님도 덜 지치세요.", "nagasaki.jpg"),
 tip(5, "04", "하루만 옮겨도<br>달라져요", "토요일에 떠나 화요일에 오는 표가<br>제일 먼저, 제일 비싸게 나가요.<br><b>금요일 출발이나 수요일 도착</b>으로<br>하루만 옮겨 보면 요금이 내려가는<br>경우가 많아요. 같이 비교해 드릴게요."),
 tip(6, "05", "여권 날짜부터 보세요", "남은 기간이 <b>6개월이 안 되면</b><br>못 들어가는 나라가 있어요.<br>새로 만드는 데도 시간이 걸려서<br>연휴 바로 전엔 늦을 수 있어요.<br><br>가족 여권까지 오늘 한 번 확인해 보세요."),
 end("가고 싶은 곳만<br>말씀해 주세요", "날짜, 인원, 대략의 예산만 알려 주시면<br>연휴에 맞는 일정으로 찾아 드려요.", "연휴 출발 표는 빨리 빠져요 · 날짜와 인원부터 정해 두세요", 7),
]

# ---------- #06 5/17 부산 출발 크루즈 취소료 (실장님 자료 '크루즈 여행 취소 안내' 기준) ----------
page, tip, end = make("#06", 7)
cover05 = f"""<html><head><style>{CSS}
body{{background:#1F2A44}}
.bg{{position:absolute;inset:0;background:url(20260528_100327.jpg) 45% center/cover}}
.gr{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,26,44,0) 30%,rgba(20,26,44,.88) 70%,rgba(20,26,44,.96))}}
.tag{{position:absolute;left:72px;top:760px;background:#E2674A;color:#fff;font-size:30px;font-weight:700;padding:10px 24px;border-radius:40px}}
.big{{position:absolute;left:72px;right:60px;top:850px;color:#fff;font-size:84px;font-weight:900;line-height:1.2}}
.sub{{position:absolute;left:72px;top:1140px;color:#E9E2D4;font-size:34px}}
.ft2{{position:absolute;bottom:52px;left:72px;color:#B9B2A4;font-size:24px}}
</style></head><body><div class=bg></div><div class=gr></div>
<div class=tag>이실장의 여행 상담실 #06</div>
<div class=big>크루즈 취소하면<br>얼마 돌려받을까?</div>
<div class=sub>5월 17일 부산 출발 · 날짜별로 정리했어요</div>
<div class=ft2>여행컨설턴트 이실장 · @knowtip_lee</div></body></html>"""
rows = [("~ 2월 15일", "출발 91일 전까지", "예약금 돌려받아요", "#1F6E6E"), ("2월 16일 ~ 3월 17일", "61일 전까지", "요금의 30%", "#1F2A44"),
        ("3월 18일 ~ 4월 16일", "31일 전까지", "요금의 50%", "#1F2A44"), ("4월 17일 ~ 5월 1일", "16일 전까지", "요금의 80%", "#1F2A44"),
        ("5월 2일 ~ 5월 17일", "출발 직전", "요금의 100%", "#E2674A")]
tbl = "".join(f"<div class=r><div><div class=dt>{a}</div><div class=sm>{b}</div></div><div class=v style='color:{c}'>{v}</div></div>" for a, b, v, c in rows)
table05 = page(f"""<style>.num2{{position:absolute;left:72px;top:150px;font-size:120px;font-weight:900;color:#E2674A;line-height:1}}
.t2{{position:absolute;left:72px;right:72px;top:290px;font-size:58px;font-weight:900;line-height:1.25}}
.tb{{position:absolute;left:72px;right:72px;top:440px;background:#fff;border-radius:28px;padding:10px 44px}}
.r{{display:flex;justify-content:space-between;align-items:center;padding:16px 0;border-bottom:2px solid #EEE7DA}}
.r:last-child{{border-bottom:0}}
.dt{{font-size:38px;font-weight:700}} .sm{{font-size:26px;color:#9A8F7E;margin-top:4px}}
.v{{font-size:42px;font-weight:900}}
.nt{{position:absolute;left:72px;right:72px;top:1200px;font-size:28px;color:#6b7386;line-height:1.5}}</style>
<div class=num2>02</div><div class=t2>2월 16일부터는<br>취소료가 붙어요</div>
<div class=tb>{tbl}</div>
<div class=nt>취소를 알린 날 기준 · 1인 여행요금 대비</div>""", 3)
p05 = [cover05,
 tip(2, "01", "2월 15일까지는 괜찮아요", "출발 <b>91일 전인 2월 15일까지</b> 취소하면<br>걸어 둔 예약금을 돌려받아요.<br>먼저 예약해 두고 가족이랑 의논하셔도 돼요.", "20260527_153342.jpg"),
 table05,
 tip(4, "03", "취소는 평일 낮에<br>말해야 해요", "취소 접수는 <b>월~금 오전 9시~오후 6시</b>예요.<br>주말·공휴일은 접수를 안 받아요.<br><br>금요일 저녁이나 주말에 말씀하시면<br><b>다음 영업일에 접수한 걸로</b> 쳐요.<br>날짜 하루 차이로 취소료가 달라질 수 있어요."),
 tip(5, "04", "안 타면<br>한 푼도 못 받아요", "연락 없이 안 나타나면 <b>돌려받는 돈이 없어요.</b><br>배 서류가 나온 뒤에는<br>이름 변경 같은 작은 변경에도 비용이 붙어요.<br><br>크루즈 취소료는 배 회사 규정이라<br><b>예외가 없어요.</b> 일반 패키지보다 높을 수 있어요."),
 tip(6, "05", "잔금 내기 전에<br>마음 정하세요", "잔금 마감과 취소료 시작이<br><b>거의 같은 때(2월 중순)</b>예요.<br><br>잔금 내기 전에 가족 일정, 건강, 휴가를<br>한 번 더 확인해 보세요.<br>그다음부터는 날짜가 곧 돈이에요."),
 end("날짜가 헷갈리면<br>물어보세요", "인원과 출발 가능 여부만 말씀해 주시면<br>취소 규정까지 같이 짚어 드려요.", "취소·변경은 꼭 담당자에게 직접 · 인터넷으로는 안 돼요", 7),
]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for date, pages in (("2027-01-05", p04w), ("2027-01-07", p04), ("2027-01-09", p05)):
            out = f"{ROOT}/posts/{date}"; os.makedirs(out, exist_ok=True)
            for i, h in enumerate(pages, 1):
                hp = f"{WORK}/{date}_{i}.html"; open(hp, "w").write(h)
                await pg.goto(f"file://{hp}"); await pg.wait_for_timeout(500)
                png = f"{WORK}/{date}_{i}.png"; await pg.screenshot(path=png)
                Image.open(png).convert("RGB").save(f"{out}/{i}.jpg", quality=93)
        await b.close()
asyncio.run(main())
