import asyncio
from playwright.async_api import async_playwright
CSS="""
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
def page(body,n):
    return f"<html><head><style>{CSS}</style></head><body><div class=hd><span>이실장의 여행 상담실</span><span>#01</span></div>{body}<div class=ft><span>@knowtip_lee</span><span>{n} / 7</span></div></body></html>"
def tip(n,num,title,text,img=None):
    if img:
        b=f"<div class=ph style=\"background-image:url({img})\"></div><div class=num style='top:770px'>{num}</div><div class=tt style='top:900px'>{title}</div><div class=bd style='top:1000px'>{text}</div>"
    else:
        b=f"<div class=num style='top:250px;font-size:200px'>{num}</div><div class=tt style='top:500px;font-size:72px'>{title}</div><div class=bd style='top:720px;font-size:40px'>{text}</div>"
    return page(b,n)
cover=f"""<html><head><style>{CSS}
body{{background:#1F2A44}}
.bg{{position:absolute;inset:0;background:url(20260528_100327.jpg) center/cover}}
.gr{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,26,44,0) 30%,rgba(20,26,44,.88) 72%,rgba(20,26,44,.96))}}
.tag{{position:absolute;left:72px;top:760px;background:#E2674A;color:#fff;font-size:30px;font-weight:700;padding:10px 24px;border-radius:40px}}
.big{{position:absolute;left:72px;right:60px;top:850px;color:#fff;font-size:88px;font-weight:900;line-height:1.2}}
.sub{{position:absolute;left:72px;top:1140px;color:#E9E2D4;font-size:34px}}
.ft2{{position:absolute;bottom:52px;left:72px;color:#B9B2A4;font-size:24px}}
</style></head><body><div class=bg></div><div class=gr></div>
<div class=tag>이실장의 여행 상담실 #01</div>
<div class=big>부모님 첫 크루즈,<br>예약 전에 꼭 볼 5가지</div>
<div class=sub>상담하면서 제일 많이 받은 질문만 모았어요</div>
<div class=ft2>여행컨설턴트 이실장 · @knowtip_lee</div></body></html>"""
pages=[cover,
 tip(2,"01","객실 '위치'는 고를 수 없어요","내측, 오션뷰, 발코니 같은 <b>객실 종류</b>는 고를 수 있지만<br>몇 층, 어느 쪽인지는 <b>랜덤 배정</b>이에요.<br>창밖 보며 쉬고 싶은 부모님이면 창 있는 방으로,<br>멀미가 걱정되면 멀미약을 꼭 챙기세요.","20260527_153342.jpg"),
 tip(3,"02","여권 남은 기간부터","크루즈는 여러 나라 항구에 내려요.<br>출발일 기준으로 <b>6개월 이상</b> 남아 있어야<br>마음 편해요. 영문 이름도 예약할 때<br>여권과 똑같이 넣어야 해요.<br><br>예약 전에 여권 사진 한 장 보내 주시면<br>제가 같이 확인해 드려요."),
 tip(4,"03","기항지는 생각보다 많이 걸어요","항구에 내려 관광하면 언덕, 계단이 꽤 있어요.<br>무릎이 불편하시면 <b>걷는 양이 적은 일정</b>인지,<br>내리지 않고 배에서 쉬어도 되는지<br>미리 물어보세요.","nagasaki.jpg"),
 tip(5,"04","'총액'으로 물어보세요","식사는 대부분 포함이지만 <b>음료, 술, 선상 팁</b>은<br>따로 내는 경우가 많아요. 상품마다 달라서<br>견적 받을 때 \"현지에서 더 내는 돈까지<br>합치면 얼마예요?\" 하고 물어보는 게 좋아요.","20260527_195129.jpg"),
 tip(6,"05","약은 넉넉하게, 멀미약은 미리","평소 드시는 약은 <b>여행 일수보다 2~3일 치 더</b><br>챙기세요. 멀미약은 배가 출발하기 전에<br>먹어야 효과가 있어요.<br><br>배 안에도 의무실이 있지만<br>진료비가 꽤 비싸요. 여행자보험은 꼭이요."),
]
end=f"""<html><head><style>{CSS}
.q{{position:absolute;left:72px;right:72px;top:200px;font-size:76px;font-weight:900;line-height:1.25}}
.s{{position:absolute;left:72px;right:72px;top:430px;font-size:36px;line-height:1.6;color:#3a4358}}
.card{{position:absolute;left:72px;right:72px;top:640px;background:#1F2A44;border-radius:32px;padding:56px 56px;color:#fff}}
.card .n{{font-size:30px;color:#C9C2B4}}
.card .p{{font-size:68px;font-weight:900;margin:14px 0 30px;letter-spacing:0.01em}}
.pill{{display:inline-block;background:#FEE500;color:#191919;font-size:32px;font-weight:700;padding:16px 34px;border-radius:50px}}
.bad{{position:absolute;left:72px;right:72px;top:1105px;border:3px solid #E2674A;color:#E2674A;border-radius:20px;padding:22px 30px;font-size:30px;font-weight:700;line-height:1.5}}
</style></head><body><div class=hd><span>이실장의 여행 상담실</span><span>#01</span></div>
<div class=q>모르면 물어보는 게<br>제일 빨라요</div>
<div class=s>저장해 두셨다가 예약할 때 꺼내 보세요.<br>부모님 상황 말씀해 주시면 맞는 배, 맞는 방 골라 드려요.</div>
<div class=card><div class=n>여행컨설턴트 이실장</div><div class=p>010-2485-5689</div><span class=pill>카톡 상담은 프로필 링크에서</span></div>
<div class=bad>5월 17일 부산 출발 크루즈, 12월 31일까지 조기예약 할인 중</div>
<div class=ft><span>@knowtip_lee</span><span>7 / 7</span></div></body></html>"""
pages.append(end)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(pages,1):
            open(f'p{i}.html','w').write(h)
            await pg.goto(f'file:///home/claude/card01/p{i}.html'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'상담실01_{i}.png')
        await b.close()
asyncio.run(main())
