# Ícono 1024x1024 de la app de TikTok de Cashtory HQ: fondo oscuro con brillo, "C" dorada atravesada como signo de moneda y "HQ".
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = 1024; F = 'C:/Windows/Fonts/'
bg = Image.new('RGB', (S, S), (8, 10, 14)); d = ImageDraw.Draw(bg)
for r in range(700, 0, -4):  # brillo verde suave en el centro
    t = 1 - r / 700; d.ellipse([S/2-r, S/2-80-r, S/2+r, S/2-80+r], fill=(int(8+20*t), int(10+70*t), int(14+40*t)))
bg = bg.filter(ImageFilter.GaussianBlur(30))
gold = Image.new('RGB', (S, S)); g = ImageDraw.Draw(gold)
for y in range(S):  # degradado dorado de arriba (claro) a abajo (oscuro)
    t = y / S; g.line([(0, y), (S, y)], fill=(int(255-50*t), int(214-80*t), int(90-60*t)))
mask = Image.new('L', (S, S), 0); m = ImageDraw.Draw(mask)
fc = ImageFont.truetype(F + 'ariblk.ttf', 640)
m.text((S/2, 440), 'C', font=fc, anchor='mm', fill=255)
m.rectangle([S/2-26, 120, S/2+26, 760], fill=255)  # barra vertical: la C se vuelve signo de dinero
fh = ImageFont.truetype(F + 'ariblk.ttf', 150)
m.text((S/2, 880), 'HQ', font=fh, anchor='mm', fill=255)
glow = Image.new('RGB', (S, S), (255, 200, 80)); halo = mask.filter(ImageFilter.GaussianBlur(28)).point(lambda v: v * 0.55)
bg.paste(glow, (0, 0), halo); bg.paste(gold, (0, 0), mask)
bg.save(sys.argv[1]); assert Image.open(sys.argv[1]).size == (S, S)
