from pathlib import Path
from PIL import Image, ImageOps, ImageDraw

root=Path(__file__).resolve().parent
pages=sorted(root.glob('review-*.png'))
assert len(pages)==29,len(pages)
for start in range(0,len(pages),6):
    canvas=Image.new('RGB',(1500,3*445),'#dddddd')
    draw=ImageDraw.Draw(canvas)
    for i,path in enumerate(pages[start:start+6]):
        im=Image.open(path).convert('RGB')
        im.thumbnail((740,417))
        x=(i%2)*750+5
        y=(i//2)*445+20
        canvas.paste(im,(x,y))
        draw.text((x,y-17),f'Slajd {start+i+1}',fill='black')
    canvas.save(root/f'contact-new-{start//6+1}.png')
print('Utworzono 5 plansz do przeglądu 29 slajdów.')
