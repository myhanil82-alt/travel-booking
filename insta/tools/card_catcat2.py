# 깟깟마을 2편 카드뉴스 (2026-12-23 아침 8시, 12/22 릴스와 한 묶음). 12/19 판시판 카드와 같은 "이실장 픽 · 사파" 틀.
import asyncio, os, shutil
from playwright.async_api import async_playwright
from PIL import Image, ImageOps, ImageFile, ImageFilter
ImageFile.LOAD_TRUNCATED_IMAGES = True

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
WORK = "/home/claude/catcat/card"; os.makedirs(WORK, exist_ok=True)
for f in os.listdir(f"{HERE}/fonts"): shutil.copy(f"{HERE}/fonts/{f}", WORK)
M = "/mnt/user-data/uploads/사파/MYBOX/"; MT = "/home/claude/catcat/mt/"
def prep(src, name, blur_boxes=()):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB"); im.thumbnail((1800, 1800))
    for b in blur_boxes:  # (x0,y0,x1,y1) 비율 — 얼굴 흐리게
        box = tuple(int(v * s) for v, s in zip(b, (im.width, im.height, im.width, im.height)))
        im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(18)), box)
    im.save(f"{WORK}/{name}.jpg", quality=92); return f"{name}.jpg"
P = {
 "cover": prep(MT + "09.jpg", "cover"),
 "road": prep(MT + "05.jpg", "road"),
 "night": prep(M + "20260208_192051.jpg", "night"),
 "lantern": prep(M + "20260207_183738.jpg", "lantern"),
 "fish": prep(M + "20260208_175631.jpg", "fish"),
 "village": prep(M + "20260208_102759.jpg", "village"),
 "craft": prep(M + "20260208_095900.jpg", "craft"),
}
TOTAL = 8
CSS = """
@font-face{font-family:N;src:url(NotoSansKR-Regular.otf);font-weight:400}
@font-face{font-family:N;src:url(NotoSansKR-Bold.otf);font-weight:700}
@font-face{font-family:N;src:url(NotoSansKR-Black.otf);font-weight:900}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:N;background:#F6F1E8;color:#1F2A44;position:relative;overflow:hidden;letter-spacing:-0.02em}
.hd{position:absolute;top:56px;left:72px;right:72px;display:flex;justify-content:space-between;font-size:26px;font-weight:700}
.hd span:last-child{color:#9A8F7E;font-weight:400}
.ph{position:absolute;top:130px;left:72px;right:72px;height:600px;border-radius:28px;background-size:cover;background-position:center}
.cr{position:absolute;right:16px;bottom:14px;background:rgba(0,0,0,.45);color:#fff;font-size:20px;padding:4px 12px;border-radius:14px}
.lb{position:absolute;left:72px;top:775px;font-size:32px;font-weight:700;color:#E2674A}
.tt{position:absolute;left:72px;right:72px;top:825px;font-size:56px;font-weight:900;line-height:1.25}
.bd{position:absolute;left:72px;right:72px;top:915px;font-size:34px;line-height:1.62;color:#3a4358}
.bd b{color:#1F2A44;background:linear-gradient(transparent 62%,#F7C9B9 62%)}
.sm{font-size:26px;color:#8a8273;margin-top:14px;line-height:1.5}
.ft{position:absolute;bottom:52px;left:72px;right:72px;display:flex;justify-content:space-between;font-size:24px;color:#9A8F7E}
"""
HD = "<div class=hd><span>이실장 픽 · 사파</span><span>하노이+사파 3박 5일</span></div>"
def page(n, img, credit, label, title, body, small=""):
    sm = f"<div class=sm>{small}</div>" if small else ""
    return (f"<html><head><style>{CSS}</style></head><body>{HD}<div class=ph style=\"background-image:url({img})\"><span class=cr>{credit}</span></div>"
            f"<div class=lb>{label}</div><div class=tt>{title}</div><div class=bd>{body}{sm}</div>"
            f"<div class=ft><span>@knowtip_lee</span><span>{n} / {TOTAL}</span></div></body></html>")
MTC, ME = "사진: 여행사 일정표", "직접 촬영"
cover = f"""<html><head><style>{CSS}
body{{background:#1F2A44}}
.bg{{position:absolute;inset:0;background:url({P['cover']}) 45% center/cover}}
.gr{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,26,44,0) 30%,rgba(20,26,44,.88) 72%,rgba(20,26,44,.96))}}
.tag{{position:absolute;left:72px;top:720px;background:#E2674A;color:#fff;font-size:30px;font-weight:700;padding:10px 24px;border-radius:40px}}
.big{{position:absolute;left:72px;right:60px;top:810px;color:#fff;font-size:86px;font-weight:900;line-height:1.2}}
.sub{{position:absolute;left:72px;top:1110px;color:#E9E2D4;font-size:34px}}
.ft2{{position:absolute;bottom:52px;left:72px;right:72px;display:flex;justify-content:space-between;color:#B9B2A4;font-size:24px}}
</style></head><body><div class=bg></div><div class=gr></div>
<div class=tag>이실장 픽 · 사파</div>
<div class=big>깟깟마을 2편,<br>사파는 이렇게 즐겨요</div>
<div class=sub>어제 릴스 그 마을 · 가는 길부터 별미까지</div>
<div class=ft2><span>여행컨설턴트 이실장 · @knowtip_lee</span><span>사진: 여행사 일정표</span></div></body></html>"""
pages = [cover,
 page(2, P["road"], MTC, "가는 길", "하노이에서 차로 4~5시간",
      "중간에 <b>휴게소</b>에 들러 쉬었다 가요.<br>사파에 가까워지면 창밖으로<br>계단식 논과 산이 이어져요.",
      "멀미가 있으시면 약을 미리 챙기세요."),
 page(3, P["night"], ME, "호텔", "호텔이 시내 한가운데예요",
      "투숙 호텔이 <b>사파 시내 중심</b>에 있어서<br>일정이 끝나면 그냥 걸어 나가 구경하시면 돼요.<br>저녁 먹고 산책 나가기 딱 좋아요."),
 page(4, P["lantern"], ME, "여행자 특전", "걸어서 5분, 마사지 거리",
      "호텔에서 5분만 걸으면 마사지 가게가<br>줄지어 있어요. <b>2시간에 1만 5천 원 안팎</b>.<br>따로 옵션 신청할 필요 없이 편하게 들르세요.",
      "가격은 가게와 시기마다 조금씩 달라요."),
 page(5, P["fish"], ME, "사파 별미", "철갑상어 요리",
      "사파는 달랏처럼 서늘한 <b>고산지대</b>라<br>차가운 물에서 철갑상어와 연어를 키워요.<br>그래서 회, 샐러드, 전골로 먹는<br>철갑상어 요리가 사파 특식이에요.",
      "현지에선 철갑상어를 '까떰'이라고 불러요."),
 page(6, P["village"], ME, "2일차", "깟깟마을, 사파의 민속촌",
      "몽족이 옛 생활을 그대로 이어 가는 마을이에요.<br>우리 민속촌처럼 관광지가 되긴 했지만<br><b>폭포, 나무집, 전통 옷</b>이 어우러져<br>그래도 참 멋스러워요."),
 page(7, P["craft"], ME, "쇼핑", "손으로 만든 옷·소품, 저렴해요",
      "한 땀 한 땀 손으로 수놓은 <b>옷, 가방,<br>액세서리</b>를 정말 저렴하게 팔아요.<br>베트남 돈(동)으로 사니까<br>잔돈으로 미리 바꿔 가세요."),
]
pages.append(f"""<html><head><style>{CSS}
.q{{position:absolute;left:72px;right:72px;top:200px;font-size:76px;font-weight:900;line-height:1.25}}
.s{{position:absolute;left:72px;right:72px;top:430px;font-size:36px;line-height:1.6;color:#3a4358}}
.card{{position:absolute;left:72px;right:72px;top:640px;background:#1F2A44;border-radius:32px;padding:56px 56px;color:#fff}}
.card .n{{font-size:30px;color:#C9C2B4}}
.card .p{{font-size:68px;font-weight:900;margin:14px 0 30px;letter-spacing:0.01em}}
.pill{{display:inline-block;background:#FEE500;color:#191919;font-size:32px;font-weight:700;padding:16px 34px;border-radius:50px}}
.bad{{position:absolute;left:72px;right:72px;top:1105px;border:3px solid #E2674A;color:#E2674A;border-radius:20px;padding:22px 30px;font-size:30px;font-weight:700;line-height:1.5}}
</style></head><body>{HD}
<div class=q>사파, 언제 가면<br>좋을지 물어보세요</div>
<div class=s>출발 날짜, 일정, 금액은 그때그때 달라요.<br>원하시는 날짜 말씀해 주시면 바로 찾아 드릴게요.</div>
<div class=card><div class=n>여행컨설턴트 이실장</div><div class=p>010-2485-5689</div><span class=pill>카톡 상담은 프로필 링크에서</span></div>
<div class=bad>제가 직접 다녀온 일정이라 궁금한 건 다 답해 드려요</div>
<div class=ft><span>@knowtip_lee</span><span>{TOTAL} / {TOTAL}</span></div></body></html>""")

async def main():
    out = f"{ROOT}/posts/2026-12-23"; os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, h in enumerate(pages, 1):
            hp = f"{WORK}/p{i}.html"; open(hp, "w").write(h)
            await pg.goto(f"file://{hp}"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"{WORK}/p{i}.png")
            Image.open(f"{WORK}/p{i}.png").convert("RGB").save(f"{out}/{i}.jpg", quality=93)
        await b.close()
asyncio.run(main())
