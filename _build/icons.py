from PIL import Image, ImageDraw, ImageFont
def icon(S, path, pad=0.0):
    im=Image.new('RGB',(S,S),'#FFC93C'); d=ImageDraw.Draw(im)
    # sun rays circle
    d.ellipse([S*.62,-S*.18,S*1.18,S*.38],fill='#FFE08A')
    f=ImageFont.truetype('fonts/Baloo2-800.woff2',int(S*.34*(1-pad))); f.set_variation_by_axes([800])
    for txt,col,y in (('abc','#E8453C',.30),('123','#2F6FD6',.66)):
        bb=d.textbbox((0,0),txt,font=f,anchor='mm')
        d.text((S/2+S*.012,S*(.5+(y-.5)*(1-pad))+S*.012),txt,font=f,fill='#00000030',anchor='mm')
        d.text((S/2,S*(.5+(y-.5)*(1-pad))),txt,font=f,fill=col,anchor='mm',stroke_width=max(2,S//60),stroke_fill='white')
    im.save(path)
icon(512,'app/icons/icon-512.png'); icon(192,'app/icons/icon-192.png'); icon(180,'app/icons/apple-touch-icon.png')
icon(512,'app/icons/maskable-512.png',pad=.25)
