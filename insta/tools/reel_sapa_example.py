import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
D = "/mnt/user-data/uploads/Downloads/"
M = "/mnt/user-data/uploads/Desktop/사파/MYBOX/"
P = "/home/claude/sapa/src/"
MUSIC = "/mnt/user-data/uploads/Desktop/릴스bgm/Chill Future Bass Instrumental, Warm Synth Pads, Gentle Sidechain, Sunset Dri....mp3"
OUT = "/home/claude/sapa/out"
os.makedirs(OUT, exist_ok=True)
FB = "/home/claude/work/NotoSansKR-Black.otf"
FBo = "/home/claude/work/NotoSansKR-Bold.otf"
FR = "/home/claude/work/NotoSansKR-Regular.otf"
BEAT = 0.6
OPEN = 3.04
XF = 0.3

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:]); raise SystemExit(1)

def inp(src, st, dur):
    if src.endswith(".jpg"):
        return ["-loop", "1", "-framerate", "30", "-t", str(dur + 0.3), "-i", src]
    return ["-ss", str(st), "-t", str(dur + 0.3), "-i", src]

def shadow_text(img, xy, text, font, fill, blur=10, alpha=170, spacing=0):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0], xy[1] + 4), text, font=font, fill=(0, 0, 0, alpha), anchor="mm")
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(img).text(xy, text, font=font, fill=fill, anchor="mm")

def spaced(s, n=1):
    return (" " * n).join(list(s))

# ---------- 1. opening: five vertical strips + spaced title ----------
STRIPS = [  # (src, start, x-center 0..1)
    (D + "16395998_1080_1920_60fps.mp4", 1.0, 0.5),
    (M + "20260208_095603.mp4", 1.0, 0.45),
    (P + "20260208_102759.jpg", 0, 0.5),
    (D + "16094838_1080_1920_30fps.mp4", 2.0, 0.4),
    (M + "20260208_100025.mp4", 1.5, 0.55),
]
sw = W // 5
args = []
fc = []
for i, (s, st, xc) in enumerate(STRIPS):
    tmp = f"{OUT}/strip_{i}.mp4"
    run(["ffmpeg", "-y", "-v", "error", *inp(s, st, OPEN + XF), "-vf",
         f"fps=30,scale=-2:{H}:flags=lanczos,setsar=1,crop={sw}:{H}:x='(iw-ow)*{xc}':y=0,eq=brightness=-0.10:saturation=0.9,format=yuv420p",
         "-t", str(OPEN + XF + 0.1), "-c:v", "libx264", "-preset", "slow", "-crf", "12", tmp])
    args += ["-i", tmp]
    fc.append(f"[{i}:v]setpts=PTS-STARTPTS[s{i}]")
fc.append(f"color=c=black:s={W}x{H}:r=30:d={OPEN + XF}[bg0]")
prev = "bg0"
for i in range(5):
    delay = 0.07 * i
    # each strip slides up from below, staggered
    y = f"'if(lt(t,{delay}),{H},{H}*pow(max(0,1-(t-{delay})/0.45),3))'"
    fc.append(f"[{prev}][s{i}]overlay=x={i*sw}:y={y}:eval=frame[o{i}]")
    prev = f"o{i}"
# thin dividers
title = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dd = ImageDraw.Draw(title)
for i in range(1, 5):
    dd.line((i * sw, 0, i * sw, H), fill=(0, 0, 0, 160), width=3)
shadow_text(title, (W // 2, 820), spaced("WHERE IS", 1), ImageFont.truetype(FBo, 58), (255, 255, 255, 255), blur=12, alpha=200)
shadow_text(title, (W // 2, 960), spaced("깟깟마을", 1) + " ?", ImageFont.truetype(FB, 150), (255, 255, 255, 255), blur=16, alpha=210)
title.save(f"{OUT}/title.png")
args += ["-loop", "1", "-t", str(OPEN + XF), "-i", f"{OUT}/title.png"]
fc.append(f"[5:v]format=rgba,fade=in:st=0.55:d=0.35:alpha=1[tt]")
fc.append(f"[{prev}][tt]overlay=0:0,format=yuv420p[v]")
run(["ffmpeg", "-y", "-v", "error", *args, "-filter_complex", ";".join(fc), "-map", "[v]", "-t", str(OPEN + XF),
     "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-r", "30", f"{OUT}/seg_00.mp4"])
print("opening done")

# ---------- 2. quick cuts on the beat ----------
CUTS = [  # src, start, xcenter, caption
    (D + "16395998_1080_1920_60fps.mp4", 6.0, 0.5, "구름이 걸린 산골짜기"),
    (M + "20260208_095734.mp4", 1.0, 0.5, "산비탈에 자리 잡은 마을"),
    (P + "20260208_102759.jpg", 0, 0.5, "마을 한가운데 흐르는 폭포"),
    (M + "20260208_095603.mp4", 2.0, 0.5, "알록달록 몽족 전통 옷"),
    (P + "20260208_095900.jpg", 0, 0.45, "한 땀 한 땀 손으로 수놓은 소품"),
    (M + "20260208_100025.mp4", 2.0, 0.5, "알록달록 무지개 썰매까지"),
    (P + "20260208_102320.jpg", 0, 0.55, "물 위에 비친 나무집 마을"),
    (M + "20260208_100721.mp4", 2.0, 0.5, "돌계단 따라 걷는 산책길"),
]
CUT = 1.2
tag = Image.new("RGBA", (W, H), (0, 0, 0, 0))
shadow_text(tag, (W // 2, 300), "where is 깟깟마을?", ImageFont.truetype(FBo, 44), (255, 255, 255, 235), blur=8, alpha=180)
tag.save(f"{OUT}/tag.png")
segs = [f"{OUT}/seg_00.mp4"]
lens = [OPEN + XF]
for k, (s_, st, xc, cap) in enumerate(CUTS, 1):
    dur = CUT + XF
    z0, z1 = (1.0, 1.04) if k % 2 else (1.04, 1.0)
    capimg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    capimg.alpha_composite(Image.open(f"{OUT}/tag.png"))
    band = Image.new("L", (1, 400), 0)
    for yy in range(400):
        band.putpixel((0, yy), int(120 * (1 - abs(yy - 200) / 200) ** 0.8))
    band = band.resize((W, 400))
    dark = Image.new("RGBA", (W, 400), (0, 0, 0, 0)); dark.putalpha(band)
    capimg.alpha_composite(dark, (0, 1130))
    shadow_text(capimg, (W // 2, 1330), cap, ImageFont.truetype(FB, 66), (255, 255, 255, 255), blur=12, alpha=200)
    capimg.save(f"{OUT}/cap_{k:02d}.png")
    fc = (f"[0:v]trim=0:{dur},setpts=PTS-STARTPTS,fps=30,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,setsar=1,crop={W}:{H}:x='(iw-ow)*{xc}':y='(ih-oh)/2',"
          f"scale=w='trunc({W}*({z0}+({z1}-{z0})*t/{dur})/2)*2':h='trunc({H}*({z0}+({z1}-{z0})*t/{dur})/2)*2':eval=frame:flags=lanczos,"
          f"crop={W}:{H},eq=saturation=1.06:contrast=1.03[v0];[1:v]format=rgba,fade=in:st=0.25:d=0.3:alpha=1[c];[v0][c]overlay=0:0,format=yuv420p[v]")
    out = f"{OUT}/seg_{k:02d}.mp4"
    run(["ffmpeg", "-y", "-v", "error", *inp(s_, st, dur), "-loop", "1", "-t", str(dur), "-i", f"{OUT}/cap_{k:02d}.png",
         "-filter_complex", fc, "-map", "[v]", "-t", str(dur), "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-r", "30", out])
    segs.append(out); lens.append(dur)
print("cuts done")

# ---------- 3. ending teaser ----------
END = 4.3
end1 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
shadow_text(end1, (W // 2, 760), "구름 위 몽족 마을,", ImageFont.truetype(FBo, 62), (255, 228, 160, 255))
shadow_text(end1, (W // 2, 870), "여기 어딘지 궁금하죠?", ImageFont.truetype(FB, 84), (255, 255, 255, 255))
end1.save(f"{OUT}/end1.png")
end2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle((130, 1012, 950, 1132), 60, fill=(0, 0, 0, 110))
end2.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
ImageDraw.Draw(end2).rounded_rectangle((130, 1000, 950, 1120), 60, fill=(255, 255, 255, 245))
ImageDraw.Draw(end2).text((W // 2, 1060), "가는 법·꿀팁, 다음 릴스에서!", font=ImageFont.truetype(FB, 50), fill=(20, 40, 60, 255), anchor="mm")
shadow_text(end2, (W // 2, 1215), "팔로우하고 기다려 주세요 · 여행컨설턴트 이실장", ImageFont.truetype(FR, 36), (235, 240, 245, 255), blur=6)
end2.save(f"{OUT}/end2.png")
fc = (f"[0:v]trim=0:{END*0.6},setpts=PTS-STARTPTS,setpts=PTS/0.6,fps=30,scale=-2:{H},crop={W}:{H}:x='(iw-ow)*0.5':y=0,"
      f"scale=w='trunc({W}*(1+0.06*t/{END})/2)*2':h='trunc({H}*(1+0.06*t/{END})/2)*2':eval=frame,crop={W}:{H},"
      f"eq=brightness=-0.12:saturation=0.95[v0];"
      f"[1:v]format=rgba,fade=in:st=0.4:d=0.5:alpha=1[a];[2:v]format=rgba,fade=in:st=1.6:d=0.4:alpha=1[b];"
      f"[v0][a]overlay=0:0[v1];[v1][b]overlay=0:0,fade=out:st={END-0.5}:d=0.5,format=yuv420p[v]")
run(["ffmpeg", "-y", "-v", "error", "-ss", "8", "-t", str(END), "-i", D + "16094843_1080_1920_30fps.mp4",
     "-loop", "1", "-t", str(END), "-i", f"{OUT}/end1.png", "-loop", "1", "-t", str(END), "-i", f"{OUT}/end2.png",
     "-filter_complex", fc, "-map", "[v]", "-t", str(END), "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-r", "30", f"{OUT}/seg_99.mp4"])
segs.append(f"{OUT}/seg_99.mp4")

lens.append(END)
ins = []
for sg in segs:
    ins += ["-i", sg]
fc = []
prev = "0:v"; acc = lens[0]
for i in range(1, len(segs)):
    off = acc - XF * i
    fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{i}]")
    prev = f"x{i}"; acc += lens[i]
total = acc - XF * (len(segs) - 1)
final = "/home/claude/sapa/사파_깟깟마을_릴스_시안2.mp4"
run(["ffmpeg", "-y", "-v", "error", *ins, "-i", MUSIC, "-filter_complex", ";".join(fc) + f";[{prev}]format=yuv420p[v]",
     "-map", "[v]", "-map", f"{len(segs)}:a", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-maxrate", "16M", "-bufsize", "32M",
     "-af", f"afade=t=out:st={total-1.2}:d=1.2", "-c:a", "aac", "-b:a", "256k", "-t", f"{total:.3f}", "-movflags", "+faststart", final])
print("final", final, round(total, 2))
