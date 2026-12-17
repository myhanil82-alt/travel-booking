import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

V = "/mnt/user-data/uploads/Desktop"
MUSIC = f"{V}/릴스bgm/Upbeat Acoustic Funk Instrumental, Live Slap Bass, Clean Funky Electric Guita....mp3"
OUT = "/home/claude/reel/out"
os.makedirs(OUT, exist_ok=True)
FB = "/home/claude/work/NotoSansKR-Black.otf"
FBo = "/home/claude/work/NotoSansKR-Bold.otf"
FR = "/home/claude/work/NotoSansKR-Regular.otf"
W, H = 1080, 1920

# (name, src, start, dur, mode, xcenter(0-1), speed, lines)
SHOTS = [
    ("01", "video.mp4", 0.30, 2.6, "crop", 0.56, 1.0, ["@open"]),
    ("02", "/mnt/user-data/uploads/Desktop/크루즈 사진/MYBOX/20260528_094604.mp4", 6.0, 1.4, "crop", 0.55, 1.0, ["부산항에서 바로 승선"]),
    ("03", "/home/claude/reel/vb/b03.mp4", 0.0, 1.1, "crop", 0.22, 1.0, ["한국인 인솔자가", "처음부터 끝까지"]),
    ("04", "/home/claude/reel/my/20260527_153342.jpg", 0, 1.3, "photo", 0.45, 1.0, ["호텔 같은 객실", "짐은 한 번만 풀면 끝"]),
    ("05", "/home/claude/reel/my/20260527_195129.jpg", 0, 1.3, "photo", 0.55, 1.0, ["매일 저녁 정찬 코스"]),
    ("07", "/home/claude/reel/vb/b07.mp4", 0.0, 2.0, "crop", 0.5, 1.0, ["선상 파티에", "다 같이 춤까지"]),
    ("08", "/home/claude/reel/my/20260529_181517.jpg", 0, 1.2, "photo", 0.5, 1.0, ["매일 밤 공연"]),
    ("09", "/home/claude/reel/my/20260530_165328.jpg", 0, 1.2, "photo", 0.5, 1.0, ["수영장에 워터슬라이드까지"]),
    ("10", "/home/claude/reel/my/20260527_161308.jpg", 0, 1.2, "photo", 0.5, 1.0, ["배 안이 하나의 도시"]),
    ("11", "/home/claude/reel/vb/b11.mp4", 0.0, 1.6, "crop", 0.5, 1.0, ["바다 보며 아침 산책"]),
    ("11b", "/home/claude/reel/my/nagasaki.jpg", 0, 1.4, "pan", 0.5, 1.0, ["나가사키 야경"]),
    ("12", "/mnt/user-data/uploads/Downloads/15496673_2160_3840_30fps.mp4", 4.6, 1.2, "crop", 0.5, 1.0, ["상하이 야경"]),
    ("13", "/home/claude/reel/my/20260528_100327.jpg", 0, 3.0, "end", 0.42, 1.0, []),
]


def shadow_text(draw_img, xy, text, font, fill, anchor="mm", blur=10, shadow_alpha=150):
    sh = Image.new("RGBA", draw_img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0], xy[1] + 4), text, font=font, fill=(0, 0, 0, shadow_alpha), anchor=anchor)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    draw_img.alpha_composite(sh)
    ImageDraw.Draw(draw_img).text(xy, text, font=font, fill=fill, anchor=anchor)


def caption_png(lines, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if not lines:
        im.save(path); return
    if lines[0] == "@open":
        shadow_text(im, (W // 2, 520), "부모님의 놀이터,", ImageFont.truetype(FB, 104), (255, 255, 255, 255), blur=12, shadow_alpha=170)
        shadow_text(im, (W // 2, 645), "크루즈", ImageFont.truetype(FB, 128), (255, 214, 120, 255), blur=12, shadow_alpha=170)
        shadow_text(im, (W // 2, 790), "진짜 효도여행,", ImageFont.truetype(FBo, 54), (255, 255, 255, 255), blur=8)
        shadow_text(im, (W // 2, 862), "크루즈라는 거 아실까요?", ImageFont.truetype(FBo, 54), (255, 255, 255, 255), blur=8)
        im.save(path); return
    f = ImageFont.truetype(FB, 84 if max(len(l) for l in lines) <= 10 else 72)
    y = {"상하이 야경": 1230, "나가사키 야경": 330}.get(lines[0], 560)
    for i, l in enumerate(lines):
        shadow_text(im, (W // 2, y + i * 112), l, f, (255, 255, 255, 255), shadow_alpha=170)
    im.save(path)


def end_png(path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    panel = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(panel).rectangle((0, 290, W, 960), fill=(8, 22, 40, 135))
    panel = panel.filter(ImageFilter.GaussianBlur(60))
    im.alpha_composite(panel)
    gold = (255, 214, 120, 255)
    shadow_text(im, (W // 2, 400), "부산에서 타고 부산으로 · 5박 6일", ImageFont.truetype(FBo, 46), gold, blur=8)
    shadow_text(im, (W // 2, 530), "올해 어버이날 선물은", ImageFont.truetype(FB, 82), (255, 255, 255, 255))
    shadow_text(im, (W // 2, 645), "바다 위 여행으로", ImageFont.truetype(FB, 82), (255, 255, 255, 255))
    shadow_text(im, (W // 2, 770), "2027. 5. 17 부산 출항", ImageFont.truetype(FB, 60), gold, blur=8)
    # discount badge
    bd = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(bd)
    d.rounded_rectangle((110, 850, 970, 990), 30, fill=(226, 59, 59, 250))
    d.text((W // 2, 893), "12월 31일까지 완납 시 조기예약 할인", font=ImageFont.truetype(FBo, 38), fill=(255, 236, 200, 255), anchor="mm")
    d.text((W // 2, 948), "1인 30만~최대 50만원", font=ImageFont.truetype(FB, 50), fill=(255, 255, 255, 255), anchor="mm")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((110, 862, 970, 1002), 30, fill=(0, 0, 0, 100))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    im.alpha_composite(bd)
    # contact card
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    x0, y0, x1, y1 = 150, 1040, 930, 1420
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 14, x1, y1 + 14), 36, fill=(0, 0, 0, 110))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    cd.rounded_rectangle((x0, y0, x1, y1), 36, fill=(255, 255, 255, 245))
    navy = (15, 42, 68, 255)
    cd.text((W // 2, y0 + 65), "여행컨설턴트 이실장", font=ImageFont.truetype(FBo, 42), fill=(120, 130, 145, 255), anchor="mm")
    cd.text((W // 2, y0 + 140), "010-2485-5689", font=ImageFont.truetype(FB, 72), fill=navy, anchor="mm")
    px0, py0, px1, py1 = x0 + 60, y0 + 220, x1 - 60, y0 + 325
    cd.rounded_rectangle((px0, py0, px1, py1), 52, fill=(254, 229, 0, 255))
    cd.text((W // 2, (py0 + py1) // 2), "카톡 상담은 프로필 링크에서", font=ImageFont.truetype(FB, 40), fill=(40, 30, 10, 255), anchor="mm")
    im.alpha_composite(card)
    im.save(path)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-1500:])
        raise SystemExit(1)


segs = []
for name, src, st, dur, mode, xc, speed, lines in SHOTS:
    ov = f"{OUT}/cap_{name}.png"
    if mode == "end":
        end_png(ov)
    else:
        caption_png(lines, ov)
    srcdur = dur * speed
    grade = "eq=saturation=1.08:contrast=1.03"
    if mode == "pan":
        vf = (f"[0:v]trim=0:{srcdur},setpts=PTS-STARTPTS,fps=30,split[a][b];"
              f"[a]scale=-2:{H},crop={W}:{H},boxblur=30:2,eq=brightness=-0.12[bg];"
              f"[b]scale=-2:1100:flags=bicubic,crop={W}:1100:x='(iw-ow)*(0.15+0.55*t/{dur})':y=0[fg];[bg][fg]overlay=0:(H-h)/2+60,{grade}[v0]")
    elif mode == "fit":
        vf = (f"[0:v]trim=0:{srcdur},setpts=PTS-STARTPTS,fps=30,split[a][b];"
              f"[a]scale=-2:{H},crop={W}:{H},boxblur=30:2,eq=brightness=-0.08[bg];"
              f"[b]scale={W}:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2-40,{grade}[v0]")
    else:
        # cover-crop with gentle push-in (zoom 1.00 -> 1.06)
        zoom_end = 1.06
        sp = f",setpts=PTS/{speed}" if speed != 1.0 else ""
        vf = (f"[0:v]trim=0:{srcdur},setpts=PTS-STARTPTS{sp},fps=30,scale=-2:{H}:flags=bicubic,"
              f"crop={W}:{H}:x='(iw-ow)*{xc}':y=0,"
              f"scale=w='trunc({W}*(1+({zoom_end}-1)*t/{dur})/2)*2':h='trunc({H}*(1+({zoom_end}-1)*t/{dur})/2)*2':eval=frame:flags=bicubic,"
              f"crop={W}:{H},{grade}"
              + (",eq=brightness=-0.06" if mode == "end" else "") + "[v0]")
    fade_in = 0.12 if mode != "end" else 0.35
    vf += f";[1:v]format=rgba,fade=in:st=0.05:d={fade_in}:alpha=1[ov];[v0][ov]overlay=0:0,format=yuv420p[v]"
    out = f"{OUT}/seg_{name}.mp4"
    run(["ffmpeg", "-y", "-v", "error", *( ["-loop","1","-framerate","30","-t",str(dur+0.2),"-i",src] if src.endswith(".jpg") else ["-ss", str(st), "-t", str(srcdur + 0.2), "-i", (src if src.startswith("/") else f"{V}/{src}")] ),
         "-loop", "1", "-t", str(dur), "-i", ov,
         "-filter_complex", vf, "-map", "[v]", "-t", str(dur), "-an",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", "30", out])
    segs.append(out)
    print("done", name)

with open(f"{OUT}/list.txt", "w") as f:
    for s in segs:
        f.write(f"file '{s}'\n")
total = sum(s[3] for s in SHOTS)
final = "/home/claude/reel/크루즈_릴스_최종.mp4"
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt", "-i", MUSIC,
     "-map", "0:v", "-map", "1:a", "-c:v", "copy",
     "-af", f"afade=t=in:d=0.15,afade=t=out:st={total-0.9}:d=0.9", "-c:a", "aac", "-b:a", "192k",
     "-t", str(total), "-movflags", "+faststart", final])
print("final", final, total)
