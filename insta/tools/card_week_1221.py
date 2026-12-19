# 2026-12-21 주 카드뉴스: 상담실 #02 (설 연휴, 12/24), #03 (크루즈 조기예약 마감, 12/26)
# card_01_example.py 와 같은 디자인. 실행: python3 card_week_1221.py  (작업폴더 = 이 파일 위치 기준)
import asyncio, os, shutil
from playwright.async_api import async_playwright
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WORK = "/tmp/claude-0/-home-claude-travel-booking/6dc9ba83-8ab2-5805-8115-ba9bb2ee45a5/scratchpad/cards"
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

# ---------- #02 설 연휴 (사진 없는 달력 표지) ----------
page, tip, end = make("#02", 7)
days = [("5", "금", ""), ("6", "토", "on"), ("7", "일", "on"), ("8", "월", "on"), ("9", "화", "on"), ("10", "수", "")]
cal = "".join(f"<div class='d {c}'><div class=w>{w}</div><div class=n>{n}</div>{'<div class=s>설날</div>' if n=='7' else ('<div class=s>대체휴일</div>' if n=='9' else '')}</div>" for n, w, c in days)
cover02 = f"""<html><head><style>{CSS}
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
<div class=tag>이실장의 여행 상담실 #02</div>
<div class=big>설 연휴 나흘,<br>해외 갈까 말까?</div>
<div class=sub>지금 정하면 좋은 이유 5가지</div>
<div class=ft2>여행컨설턴트 이실장 · @knowtip_lee</div></body></html>"""
p02 = [cover02,
 tip(2, "01", "2월 6일(토)부터<br>9일(화)까지 쉬어요", "설날이 일요일이라 <b>화요일이 대체휴일</b>이에요.<br>쉬는 날만 나흘이고,<br>금요일 하루 연차를 내면 닷새가 돼요.<br><br>회사 휴가는 지금 미리 말해 두세요."),
 tip(3, "02", "늦을수록 비싸고,<br>자리도 마감돼요", "연휴엔 다들 <b>같은 날 떠나고 같은 날</b> 와요.<br>늦을수록 요금은 올라가고,<br>원하는 날짜는 <b>자리가 다 마감</b>돼요.<br><br>어디 갈지 몰라도 괜찮아요.<br>날짜랑 인원만 먼저 정해 두세요."),
 tip(4, "03", "나흘이면 가까운 나라로", "일본, 대만, 베트남처럼 <b>비행 2~5시간</b><br>거리면 나흘로도 넉넉해요.<br>이동이 짧아야 부모님도 덜 지치세요.", "nagasaki.jpg"),
 tip(5, "04", "하루만 옮겨도<br>달라져요", "토요일에 떠나 화요일에 오는 표가<br>제일 먼저, 제일 비싸게 나가요.<br><b>금요일 출발이나 수요일 도착</b>으로<br>하루만 옮겨 보면 요금이 내려가는<br>경우가 많아요. 같이 비교해 드릴게요."),
 tip(6, "05", "여권 날짜부터 보세요", "남은 기간이 <b>6개월이 안 되면</b><br>못 들어가는 나라가 있어요.<br>새로 만드는 데도 시간이 걸려서<br>연휴 바로 전엔 늦을 수 있어요.<br><br>가족 여권까지 오늘 한 번 확인해 보세요."),
 end("가고 싶은 곳만<br>말씀해 주세요", "날짜, 인원, 대략의 예산만 알려 주시면<br>연휴에 맞는 일정으로 찾아 드려요.", "5월 17일 부산 출발 크루즈, 12월 31일까지 조기예약 할인 중", 7),
]

# ---------- #03 크루즈 조기예약 마감 ----------
page, tip, end = make("#03", 6)
cover03 = f"""<html><head><style>{CSS}
body{{background:#1F2A44}}
.bg{{position:absolute;inset:0;background:url(20260527_153342.jpg) 40% center/cover}}
.gr{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,26,44,0) 30%,rgba(20,26,44,.88) 72%,rgba(20,26,44,.96))}}
.tag{{position:absolute;left:72px;top:760px;background:#E2674A;color:#fff;font-size:30px;font-weight:700;padding:10px 24px;border-radius:40px}}
.big{{position:absolute;left:72px;right:60px;top:850px;color:#fff;font-size:84px;font-weight:900;line-height:1.2}}
.sub{{position:absolute;left:72px;top:1140px;color:#E9E2D4;font-size:34px}}
.ft2{{position:absolute;bottom:52px;left:72px;color:#B9B2A4;font-size:24px}}
</style></head><body><div class=bg></div><div class=gr></div>
<div class=tag>이실장의 여행 상담실 #03</div>
<div class=big>크루즈 조기예약 할인,<br>12월 31일까지예요</div>
<div class=sub>5월 17일 부산 출발 · 마감 전에 이것만 보세요</div>
<div class=ft2>여행컨설턴트 이실장 · @knowtip_lee</div></body></html>"""
p03 = [cover03,
 tip(2, "01", "예약금만 걸어도<br>할인돼요", "<b>12월 31일까지 1인 예약금 50만 원</b>만 걸면<br>조기예약 할인가가 그대로 적용돼요.<br>잔금은 나중에 내셔도 돼요.<br><br>할인은 <b>1인 30만 원부터 최대 50만 원</b>.<br>우리 가족은 얼마 빠지는지<br>카톡으로 물어보시면 바로 계산해 드려요."),
 tip(3, "02", "취소 규정은<br>먼저 들어 두세요", "예약금 걸기 전에, 혹시 일정이 바뀌면<br><b>언제까지 얼마를 돌려받는지</b><br>미리 알고 계셔야 마음이 편해요.<br><br>예약 전에 제가 꼭 같이 짚어 드릴게요."),
 tip(4, "03", "인원과 방 개수부터", "몇 분이 가시는지, 방을 몇 개로 나눌지<br>정해져야 <b>정확한 금액</b>이 나와요.<br>부모님만 보내 드릴지, 같이 갈지<br>이번 주말에 가족끼리 얘기해 보세요.", "20260527_195129.jpg"),
 tip(5, "04", "부산에서 타고 부산으로", "공항 갈 필요 없이 <b>부산항에서 바로</b> 타는<br>5박 6일이에요. 2027년 5월 17일 출발이라<br>어버이날 선물로 미리 준비하기 좋아요.", "20260528_100327.jpg"),
 end("고민은<br>31일 전까지만", "인원과 원하는 객실 말씀해 주시면<br>할인 넣은 금액으로 바로 알려 드려요.", "12월 31일까지 1인 예약금 50만 원이면 할인가 적용", 6),
]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for date, pages in (("2026-12-24", p02), ("2026-12-26", p03)):
            out = f"{ROOT}/posts/{date}"; os.makedirs(out, exist_ok=True)
            for i, h in enumerate(pages, 1):
                hp = f"{WORK}/{date}_{i}.html"; open(hp, "w").write(h)
                await pg.goto(f"file://{hp}"); await pg.wait_for_timeout(500)
                png = f"{WORK}/{date}_{i}.png"; await pg.screenshot(path=png)
                Image.open(png).convert("RGB").save(f"{out}/{i}.jpg", quality=93)
        await b.close()
asyncio.run(main())
