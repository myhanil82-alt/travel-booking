# 5/17 부산 출발 크루즈, 조기예약 할인 마감 D-3 릴스 (2026-12-28 저녁 8시용). reel_catcat2.py 를 바탕으로 함.
# 오프닝: 사진 3줄(흰 틈) + WHERE IS / 이 크루즈?  → 장면 9개 → 내일 아침 카드뉴스 예고
# 소재: 실장님 직접 탑승 사진(insta/assets, '크루즈-블로그-JPG-26장.zip' 탑승기 = 다른 배), 여행사 객실 자료 사진
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES = True

W, H = 1080, 1920
Z = os.environ["CRUISE_ZIP"] + "/"     # 크루즈-블로그-JPG-26장.zip 푼 폴더
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets") + "/"
MUSIC = "/mnt/user-data/uploads/릴스bgm/Sunny Cruise.mp3"
OUT = os.environ["REEL_OUT"]
os.makedirs(OUT, exist_ok=True)
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
FB, FBo, FR = f"{F}/NotoSansKR-Black.otf", f"{F}/NotoSansKR-Bold.otf", f"{F}/NotoSansKR-Regular.otf"
OPEN, XF, CUT, END = 3.0, 0.3, 1.6, 3.2

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:]); raise SystemExit(1)

def still(src):
    """사진은 방향 바로잡아 PNG로 (ffmpeg가 EXIF 회전을 무시하는 경우 대비)."""
    out = f"{OUT}/st_{os.path.basename(src)}.png"
    if not os.path.exists(out):
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        if "탑승기-" in src:   # 아래 안내 띠 잘라냄 (안내는 자막으로 따로 표시)
            im = im.crop((0, 0, im.width, int(im.height * 0.92)))
        im.thumbnail((2400, 2400)); im.save(out)
    return out

def inp(src, st, dur):
    if src.lower().endswith((".jpg", ".jpeg", ".png")):
        return ["-loop", "1", "-framerate", "30", "-t", str(dur + 0.3), "-i", still(src)]
    return ["-ss", str(st), "-t", str(dur + 0.3), "-i", src]

def shadow_text(img, xy, text, font, fill, blur=10, alpha=170):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0], xy[1] + 4), text, font=font, fill=(0, 0, 0, alpha), anchor="mm")
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(img).text(xy, text, font=font, fill=fill, anchor="mm")

# ---------- 1. 오프닝: 사진 3줄 + 흰 틈 ----------
GAP = 14
sw = (W - 2 * GAP) // 3
STRIPS = [(Z + "객실사진-43-아도라-메디테라니아-하이클래스-스위트-테라스.jpg", 0, 0.3), (A + "nagasaki.jpg", 0, 0.55), (Z + "탑승기-06-코스타-세레나호-야외-워터슬라이드.jpg", 0, 0.35)]
args, fc = [], []
for i, (s, st, xc) in enumerate(STRIPS):
    tmp = f"{OUT}/strip_{i}.mp4"
    run(["ffmpeg", "-y", "-v", "error", *inp(s, st, OPEN + XF), "-vf",
         f"fps=30,scale=-2:{H}:flags=lanczos,setsar=1,crop={sw}:{H}:x='(iw-ow)*{xc}':y=0,eq=brightness=-0.06:saturation=1.05,format=yuv420p",
         "-t", str(OPEN + XF + 0.1), "-c:v", "libx264", "-preset", "medium", "-crf", "14", tmp])
    args += ["-i", tmp]; fc.append(f"[{i}:v]setpts=PTS-STARTPTS[s{i}]")
fc.append(f"color=c=white:s={W}x{H}:r=30:d={OPEN + XF}[bg0]")
prev = "bg0"
for i in range(3):
    dl = 0.09 * i
    y = f"'if(lt(t,{dl}),{H},{H}*pow(max(0,1-(t-{dl})/0.45),3))'"
    fc.append(f"[{prev}][s{i}]overlay=x={i*(sw+GAP)}:y={y}:eval=frame[o{i}]"); prev = f"o{i}"
title = Image.new("RGBA", (W, H), (0, 0, 0, 0))
shadow_text(title, (W // 2, 800), "W H E R E   I S", ImageFont.truetype(FBo, 60), (255, 255, 255, 255), blur=14, alpha=210)
shadow_text(title, (W // 2, 950), "이 크루즈 ?", ImageFont.truetype(FB, 150), (255, 255, 255, 255), blur=18, alpha=220)
pill = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
pd.rounded_rectangle((W // 2 - 300, 1080, W // 2 + 300, 1160), 40, fill=(226, 103, 74, 245))
pd.text((W // 2, 1120), "5월 17일 부산 출발 · 할인 D-3", font=ImageFont.truetype(FB, 42), fill=(255, 255, 255, 255), anchor="mm")
title.alpha_composite(pill)
ImageDraw.Draw(title).text((W - 40, H - 60), "사진: 여행사 자료 · 직접 촬영", font=ImageFont.truetype(FR, 26), fill=(255, 255, 255, 200), anchor="rm")
title.save(f"{OUT}/title.png")
args += ["-loop", "1", "-t", str(OPEN + XF), "-i", f"{OUT}/title.png"]
fc.append("[3:v]format=rgba,fade=in:st=0.5:d=0.35:alpha=1[tt]")
fc.append(f"[{prev}][tt]overlay=0:0,format=yuv420p[v]")
run(["ffmpeg", "-y", "-v", "error", *args, "-filter_complex", ";".join(fc), "-map", "[v]", "-t", str(OPEN + XF),
     "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-r", "30", f"{OUT}/seg_00.mp4"])
print("opening done")

# ---------- 2. 장면 ----------
MTC = "사진: 여행사 자료 (예시 객실)"
OWN = "직접 탑승 사진 · 판매 상품과 다른 배"
CUTS = [  # src, start, xcenter, caption lines, credit
    (Z + "탑승기-04-코스타-세레나호-크루즈-외관.jpg", 0, 0.5, ["공항 안 가도 돼요", "부산항에서 바로 타요"], OWN),
    (Z + "객실사진-21-아도라-메디테라니아-오션뷰-2인실.jpg", 0, 0.45, ["창밖이 바로 바다", "오션뷰 객실"], MTC),
    (Z + "객실사진-31-아도라-메디테라니아-발코니-2인실.jpg", 0, 0.55, ["부모님 여행엔", "발코니 객실 추천"], MTC),
    (A + "20260527_195129.jpg", 0, 0.5, ["매일 저녁", "코스 정찬"], OWN),
    (Z + "탑승기-05-코스타-세레나호-선내-라이브공연.jpg", 0, 0.5, ["밤마다", "공연과 파티"], OWN),
    (Z + "탑승기-06-코스타-세레나호-야외-워터슬라이드.jpg", 0, 0.3, ["낮에는", "수영장·워터슬라이드"], OWN),
    (A + "nagasaki.jpg", 0, 0.55, ["들르는 곳마다", "나가사키 야경"], "직접 촬영"),
    (Z + "객실사진-42-아도라-메디테라니아-하이클래스-스위트-파노라마·그랜드.jpg", 0, 0.5, ["12월 31일까지 예약하면", "1인 30만~최대 50만 원 할인"], MTC),
    (Z + "객실사진-43-아도라-메디테라니아-하이클래스-스위트-테라스.jpg", 0, 0.3, ["예약금만 걸어도", "할인가 그대로"], MTC),
]
segs, lens = [f"{OUT}/seg_00.mp4"], [OPEN + XF]
for k, (s_, st, xc, cap, credit) in enumerate(CUTS, 1):
    dur = CUT + XF
    z0, z1 = (1.0, 1.05) if k % 2 else (1.05, 1.0)
    ci = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    band = Image.new("L", (1, 520), 0)
    for yy in range(520):
        band.putpixel((0, yy), int(130 * (1 - abs(yy - 260) / 260) ** 0.8))
    dark = Image.new("RGBA", (W, 520), (0, 0, 0, 0)); dark.putalpha(band.resize((W, 520)))
    ci.alpha_composite(dark, (0, 1080))
    shadow_text(ci, (W // 2, 1280), cap[0], ImageFont.truetype(FBo, 58), (255, 228, 160, 255), blur=10, alpha=200)
    shadow_text(ci, (W // 2, 1380), cap[1], ImageFont.truetype(FB, 74), (255, 255, 255, 255), blur=12, alpha=210)
    shadow_text(ci, (W // 2, 260), "5/17 부산 출발 크루즈", ImageFont.truetype(FBo, 40), (255, 255, 255, 230), blur=8, alpha=180)
    if credit:
        ImageDraw.Draw(ci).text((W - 40, H - 60), credit, font=ImageFont.truetype(FR, 26), fill=(255, 255, 255, 200), anchor="rm")
    ci.save(f"{OUT}/cap_{k:02d}.png")
    fcs = (f"[0:v]trim=0:{dur},setpts=PTS-STARTPTS,fps=30,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,setsar=1,crop={W}:{H}:x='(iw-ow)*{xc}':y='(ih-oh)/2',"
           f"scale=w='trunc({W}*({z0}+({z1}-{z0})*t/{dur})/2)*2':h='trunc({H}*({z0}+({z1}-{z0})*t/{dur})/2)*2':eval=frame:flags=lanczos,"
           f"crop={W}:{H},eq=saturation=1.06:contrast=1.03[v0];[1:v]format=rgba,fade=in:st=0.2:d=0.3:alpha=1[c];[v0][c]overlay=0:0,format=yuv420p[v]")
    out = f"{OUT}/seg_{k:02d}.mp4"
    run(["ffmpeg", "-y", "-v", "error", *inp(s_, st, dur), "-loop", "1", "-t", str(dur), "-i", f"{OUT}/cap_{k:02d}.png",
         "-filter_complex", fcs, "-map", "[v]", "-t", str(dur), "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-r", "30", out])
    segs.append(out); lens.append(dur)
print("cuts done")

# ---------- 3. 끝: 내일 아침 카드뉴스 예고 ----------
e = Image.new("RGBA", (W, H), (0, 0, 0, 0))
shadow_text(e, (W // 2, 760), "예약금·취소 규정까지", ImageFont.truetype(FBo, 56), (255, 228, 160, 255))
shadow_text(e, (W // 2, 880), "자세한 일정은", ImageFont.truetype(FB, 84), (255, 255, 255, 255))
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle((110, 1002, 970, 1122), 60, fill=(0, 0, 0, 110))
e.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
ImageDraw.Draw(e).rounded_rectangle((110, 990, 970, 1110), 60, fill=(255, 255, 255, 245))
ImageDraw.Draw(e).text((W // 2, 1050), "내일 아침 카드뉴스로!", font=ImageFont.truetype(FB, 58), fill=(31, 42, 68, 255), anchor="mm")
shadow_text(e, (W // 2, 1200), "여행컨설턴트 이실장 · @knowtip_lee", ImageFont.truetype(FR, 36), (235, 240, 245, 255), blur=6)
e.save(f"{OUT}/end.png")
fcs = (f"[0:v]setpts=PTS-STARTPTS,fps=30,scale=-2:{H},crop={W}:{H}:x='(iw-ow)*0.55':y=0,"
       f"scale=w='trunc({W}*(1+0.05*t/{END})/2)*2':h='trunc({H}*(1+0.05*t/{END})/2)*2':eval=frame,crop={W}:{H},eq=brightness=-0.12:saturation=0.95[v0];"
       f"[1:v]format=rgba,fade=in:st=0.3:d=0.4:alpha=1[a];[v0][a]overlay=0:0,fade=out:st={END-0.5}:d=0.5,format=yuv420p[v]")
run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-t", str(END), "-i", still(A + "20260528_100327.jpg"),
     "-loop", "1", "-t", str(END), "-i", f"{OUT}/end.png", "-filter_complex", fcs, "-map", "[v]", "-t", str(END),
     "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-r", "30", f"{OUT}/seg_99.mp4"])
segs.append(f"{OUT}/seg_99.mp4"); lens.append(END)

ins = []
for sg in segs: ins += ["-i", sg]
fc = []; prev = "0:v"; acc = lens[0]
for i in range(1, len(segs)):
    fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={XF}:offset={acc - XF * i:.3f}[x{i}]"); prev = f"x{i}"; acc += lens[i]
total = acc - XF * (len(segs) - 1)
final = os.environ["REEL_FINAL"]
run(["ffmpeg", "-y", "-v", "error", *ins, "-i", MUSIC, "-filter_complex", ";".join(fc) + f";[{prev}]format=yuv420p[v]",
     "-map", "[v]", "-map", f"{len(segs)}:a", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-maxrate", "12M", "-bufsize", "24M",
     "-af", f"afade=t=out:st={total-1.2}:d=1.2", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", final])
print("final", final, round(total, 2))
