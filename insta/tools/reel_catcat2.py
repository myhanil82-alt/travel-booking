# 사파 깟깟마을 2편 릴스 (2026-12-22 저녁 8시용). reel_sapa_example.py 를 바탕으로 함.
# 오프닝: 사진 3줄(흰 틈) + WHERE IS / 깟깟마을?  → 장면 9개(1.8초, 0.3초 겹침) → 내일 아침 카드뉴스 예고
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES = True

W, H = 1080, 1920
D = "/mnt/user-data/uploads/Downloads/"
M = "/mnt/user-data/uploads/사파/MYBOX/"
MT = "/home/claude/catcat/mt/"          # 모두투어 일정표 사진 (sapa_modetour_pack.bin 에서 풂)
MUSIC = "/mnt/user-data/uploads/릴스bgm/Dreamy Downtempo Chill, Ethereal Female Vocal Chops Without Words, Asian Bamb....mp3"
OUT = "/home/claude/catcat/out"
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
STRIPS = [(MT + "09.jpg", 0, 0.45), (M + "20260208_102759.jpg", 0, 0.5), (MT + "08.jpg", 0, 0.62)]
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
shadow_text(title, (W // 2, 950), "깟깟마을 ?", ImageFont.truetype(FB, 150), (255, 255, 255, 255), blur=18, alpha=220)
pill = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
pd.rounded_rectangle((W // 2 - 200, 1080, W // 2 + 200, 1160), 40, fill=(226, 103, 74, 245))
pd.text((W // 2, 1120), "2편 · 사파 꿀팁", font=ImageFont.truetype(FB, 42), fill=(255, 255, 255, 255), anchor="mm")
title.alpha_composite(pill)
ImageDraw.Draw(title).text((W - 40, H - 60), "사진: 여행사 일정표 · 직접 촬영", font=ImageFont.truetype(FR, 26), fill=(255, 255, 255, 200), anchor="rm")
title.save(f"{OUT}/title.png")
args += ["-loop", "1", "-t", str(OPEN + XF), "-i", f"{OUT}/title.png"]
fc.append("[3:v]format=rgba,fade=in:st=0.5:d=0.35:alpha=1[tt]")
fc.append(f"[{prev}][tt]overlay=0:0,format=yuv420p[v]")
run(["ffmpeg", "-y", "-v", "error", *args, "-filter_complex", ";".join(fc), "-map", "[v]", "-t", str(OPEN + XF),
     "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-r", "30", f"{OUT}/seg_00.mp4"])
print("opening done")

# ---------- 2. 장면 ----------
MTC = "사진: 여행사 일정표"
CUTS = [  # src, start, xcenter, caption lines, credit
    (MT + "05.jpg", 0, 0.5, ["하노이에서 차로 4~5시간", "중간에 휴게소도 들러요"], MTC),
    (M + "20260208_192051.jpg", 0, 0.5, ["호텔이 시내 한가운데라", "저녁엔 자유롭게 나가요"], ""),
    (M + "20260207_183738.jpg", 0, 0.5, ["걸어서 5분, 마사지", "2시간 1만 5천 원 안팎"], ""),
    (M + "20260208_175631.jpg", 0, 0.5, ["사파 별미는", "철갑상어 요리"], ""),
    ("/home/claude/catcat/sturgeon_wrap.mp4", 0, 0.5, ["서늘한 고산지대라", "찬물에서 키워요"], ""),  # sapa special food.mp4 14초~, 얼굴 안 보이게 아래만 잘라 씀
    (MT + "09.jpg", 0, 0.45, ["깟깟마을,", "사파의 민속촌"], MTC),
    (M + "20260208_100641.mp4", 0.5, 0.5, ["한 땀 한 땀", "손으로 만든 옷"], ""),
    (M + "20260208_095900.jpg", 0, 0.5, ["소품도 저렴하게", "베트남 돈으로 사요"], ""),
    (M + "20260208_102759.jpg", 0, 0.5, ["폭포 따라 걷는", "몽족 마을"], ""),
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
    shadow_text(ci, (W // 2, 260), "깟깟마을 2편 · 사파 꿀팁", ImageFont.truetype(FBo, 40), (255, 255, 255, 230), blur=8, alpha=180)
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
shadow_text(e, (W // 2, 760), "가는 길부터 깟깟마을까지", ImageFont.truetype(FBo, 56), (255, 228, 160, 255))
shadow_text(e, (W // 2, 880), "자세한 일정은", ImageFont.truetype(FB, 84), (255, 255, 255, 255))
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle((110, 1002, 970, 1122), 60, fill=(0, 0, 0, 110))
e.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
ImageDraw.Draw(e).rounded_rectangle((110, 990, 970, 1110), 60, fill=(255, 255, 255, 245))
ImageDraw.Draw(e).text((W // 2, 1050), "내일 아침 카드뉴스로!", font=ImageFont.truetype(FB, 58), fill=(31, 42, 68, 255), anchor="mm")
shadow_text(e, (W // 2, 1200), "여행컨설턴트 이실장 · @knowtip_lee", ImageFont.truetype(FR, 36), (235, 240, 245, 255), blur=6)
e.save(f"{OUT}/end.png")
fcs = (f"[0:v]setpts=PTS-STARTPTS,fps=30,scale=-2:{H},crop={W}:{H}:x='(iw-ow)*0.5':y=0,"
       f"scale=w='trunc({W}*(1+0.05*t/{END})/2)*2':h='trunc({H}*(1+0.05*t/{END})/2)*2':eval=frame,crop={W}:{H},eq=brightness=-0.12:saturation=0.95[v0];"
       f"[1:v]format=rgba,fade=in:st=0.3:d=0.4:alpha=1[a];[v0][a]overlay=0:0,fade=out:st={END-0.5}:d=0.5,format=yuv420p[v]")
run(["ffmpeg", "-y", "-v", "error", "-ss", "4", "-t", str(END), "-i", D + "16395998_1080_1920_60fps.mp4",
     "-loop", "1", "-t", str(END), "-i", f"{OUT}/end.png", "-filter_complex", fcs, "-map", "[v]", "-t", str(END),
     "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-r", "30", f"{OUT}/seg_99.mp4"])
segs.append(f"{OUT}/seg_99.mp4"); lens.append(END)

ins = []
for sg in segs: ins += ["-i", sg]
fc = []; prev = "0:v"; acc = lens[0]
for i in range(1, len(segs)):
    fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={XF}:offset={acc - XF * i:.3f}[x{i}]"); prev = f"x{i}"; acc += lens[i]
total = acc - XF * (len(segs) - 1)
final = "/home/claude/catcat/sapa_catcat_part2_v1.mp4"
run(["ffmpeg", "-y", "-v", "error", *ins, "-i", MUSIC, "-filter_complex", ";".join(fc) + f";[{prev}]format=yuv420p[v]",
     "-map", "[v]", "-map", f"{len(segs)}:a", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-maxrate", "12M", "-bufsize", "24M",
     "-af", f"afade=t=out:st={total-1.2}:d=1.2", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", final])
print("final", final, round(total, 2))
