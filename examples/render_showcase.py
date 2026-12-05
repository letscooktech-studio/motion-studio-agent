"""Create the original Relay Grid showcase. Requires Pillow, NumPy and FFmpeg."""
from pathlib import Path
import math
import subprocess
import sys
import tempfile
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1280, 720, 30
MINT, WHITE = "#71ffe0", "#f1faff"
fonts = {n: ImageFont.truetype(sys.argv[2], n) for n in (16, 22, 28, 42, 57, 68)}
yy, xx = np.mgrid[:H, :W]
g = np.exp(-((xx-910)/490)**2-((yy-350)/310)**2)
background = Image.fromarray(np.uint8(np.dstack((8+15*g, 14+35*g, 28+52*g))))
grid = ImageDraw.Draw(background)
for x in range(32, W, 48):
    for y in range(32, H, 48):
        grid.ellipse((x, y, x+2, y+2), fill="#294158")


def ease(x):
    x = max(0, min(1, x))
    return x*x*(3-2*x)


def frame(t):
    image = background.copy()
    d = ImageDraw.Draw(image)

    def label(x, y, text, size, color=WHITE):
        d.text((x, y), text, font=fonts[size], fill=color)

    cx = 876 + 55*ease((t-2)/2)
    cy = 345
    radius = 125 + 93*ease(t/2)
    for index in range(3):
        r = radius + index*22
        d.arc((cx-r, cy-r, cx+r, cy+r), t*68+index*62, t*68+index*62+210,
              fill=("#28566a", "#4ea3a8", "#43708c")[index], width=2)
    points = {}
    for row in range(-6, 7):
        a = row*math.pi/15
        for col in range(32):
            b = col*math.tau/32 + t*.8
            depth = math.cos(a)*math.cos(b)
            if depth > -.15:
                z = radius/(1.2-.3*depth)
                points[row, col] = (cx+z*math.cos(a)*math.sin(b), cy+z*math.sin(a))
    for (row, col), (x, y) in points.items():
        for neighbor in ((row+1, col), (row, (col+1)%32)):
            if neighbor in points:
                d.line((x, y, *points[neighbor]), fill="#2b5d73")
        active = (row*19+col-int(t*16))%31 == 0
        r = 5 if active else 2
        d.ellipse((x-r,y-r,x+r,y+r), fill=MINT if active else "#559db0")

    label(64, 44, "RELAY GRID", 28, MINT)
    label(64, 85, "FICTIONAL PRODUCT DEMO", 16, "#a7c4d5")
    if t < 3:
        x = 32 + 32*ease(t*2)
        label(x, 247, "Every incident", 68)
        label(x, 329, "starts with a signal.", 57, MINT)
        label(x, 438, "Detect. Prioritize. Route.", 28)
    elif t < 9.6:
        x = 40 + 24*ease((t-3)*4)
        d.rounded_rectangle((x,162,x+584,536), 26, fill="#122037", outline="#48718a", width=2)
        label(x+27, 187, "Signal queue", 42)
        label(x+27, 247, "LIVE INCIDENTS", 16, "#a7c4d5")
        move = ease((t-4)/.72)
        rows = [(296+70*move,"Storage latency","WATCH","#eec988"),
                (366-70*move,"Checkout retries","P1",MINT),
                (436,"Worker recovered","CLEAR","#a7c4d5")]
        for y, name, status, color in rows:
            selected = status == "P1" and t >= 6.2
            d.rounded_rectangle((x+26,y,x+557,y+54), 13,
                                fill="#174451" if selected else "#1c304b",
                                outline=MINT if selected else "#294460", width=2)
            label(x+44, y+13, name, 22)
            label(x+457, y+17, status, 16, color)
        p = ease((t-4.85)/1.35)
        px, py = 615-213*p, 575-253*p-73*math.sin(math.pi*p)
        if t < 7.6:
            d.polygon(((px,py),(px+5,py+32),(px+12,py+23),(px+28,py+23)), fill=WHITE)
        if 6.2 <= t < 6.75:
            r = 10+75*(t-6.2)
            d.ellipse((px-r,py-r,px+r,py+r), outline=MINT, width=3)
        if t >= 6.2:
            p = ease((t-6.2)/1.8)
            d.line((x+557,322,x+557+290*p,322+151*p), fill=MINT, width=3)
            if t >= 8:
                y = 478 + 24*(1-ease((t-8)*4))
                d.rounded_rectangle((790,y,1172,y+83), 16, fill="#163f49", outline=MINT, width=2)
                label(815,y+12,"Assigned to Platform",28)
                label(815,y+52,"ON-CALL OWNER CONFIRMED",16,MINT)
    else:
        d.rounded_rectangle((56,205,744,506), 24, fill="#101e33", outline="#345a74")
        label(83,254,"Motion Studio Agent",57)
        label(83,334,"From brief to motion.",42,MINT)
        label(83,419,"Open-source production skills",22)
    d.line((64,655,1216,655), fill="#38536a", width=4)
    d.line((64,655,64+1152*t/12,655), fill=MINT, width=4)
    return image


def audio(path):
    t = np.arange(48000*12)/48000
    s = .025*np.sin(2*np.pi*55*t)
    for start, frequency in ((.5,220),(3,277),(4,330),(6.2,494),(8,659),(9.6,440)):
        u = t[t >= start]-start
        s[t >= start] += .15*np.sin(2*np.pi*frequency*u)*np.exp(-9*u)*np.minimum(1,240*u)
    s *= np.minimum(1,np.minimum(t*4,(12-t)*2))
    with wave.open(str(path),"wb") as output:
        output.setparams((1,2,48000,0,"NONE","not compressed"))
        output.writeframes(np.asarray(s*32767,dtype="<i2").tobytes())


def main():
    with tempfile.TemporaryDirectory() as directory:
        wav = Path(directory)/"cue.wav"
        audio(wav)
        args = ["ffmpeg","-v","error","-n","-f","rawvideo","-pixel_format","rgb24",
                "-video_size",f"{W}x{H}","-framerate",str(FPS),"-i","pipe:0","-i",str(wav),
                "-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-movflags","+faststart",sys.argv[1]]
        with subprocess.Popen(args, stdin=subprocess.PIPE) as encoder:
            with encoder.stdin:
                for index in range(12*FPS):
                    encoder.stdin.write(frame(index/FPS).tobytes())
            if encoder.wait():
                raise SystemExit("Encoding failed")


if __name__ == "__main__":
    main()
