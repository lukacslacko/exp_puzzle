"""One A4 sheet with labels generated directly from the end-face cutters.

Uses only vector paths and the two standard PDF Helvetica fonts. All drawing
coordinates below are millimetres, from the top left, with no printer margins.
"""
from pathlib import Path
from manifold3d import CrossSection as CS
from .cross import MarkedCross


def sheet():
    commands = ['2.8346456693 0 0 -2.8346456693 0 841.889764 cm']
    ink,teal,line = '.06 .15 .18','0 .36 .35','.48 .54 .54'

    def text(x,y,s,size=3.7,bold=False,color=ink):
        safe = s.replace('\\','\\\\').replace('(','\\(').replace(')','\\)')
        commands.append(f'{color} rg BT /F{1+bold} {size} Tf 1 0 0 -1 {x} {y} Tm ({safe}) Tj ET')

    def rule(x,y,x2,y2,width=.22,color=line):
        commands.append(f'{color} RG {width} w {x} {y} m {x2} {y2} l S')

    def face(p,cx,y,mirror=False,scale=1):
        w,h = p.length*2-.4, p.face-.4
        crop = CS.square((w,h)).translate((-w/2,.2))
        commands.append(f'q {scale} 0 0 {scale} {cx} {y} cm')
        commands.append(f'{line} RG .16 w {-w/2} 0 {w} {h} re S 0 g')
        for loop in (p.end_marks ^ crop).to_polygons():
            coords = [f'{(-x if mirror else x):.5f} {z-.2:.5f}' for x,z in loop]
            commands.append(coords[0]+' m '+' l '.join(coords[1:])+' l h')
        commands.append('f* Q')

    def stand(p,x,y,height):
        w,h = 2*p.length-.4,height-.4
        commands.append(f'{line} RG .16 w {x-w/2} {y} {w} {h} re S 0 g {x-.8} {y} 1.6 {h} re f')

    text(13,19,'Crossed plates',8.2,True)
    text(13,26,'End marks and cut-out labels',4.2,True,teal)
    rule(146,21,196,21,.32,ink)
    for x in (146,196):
        rule(x,19,x,23,.32,ink)
    text(151,17,'50 mm at 100% scale',4,True)
    face(MarkedCross(),43.5,34,scale=1.7)
    text(13,66,'Large dot',3.4,True)
    text(50,66,'Tall plus',3.4,True)
    text(82,36,'Read the tick over the stand stripe on each side.',3.96,True)
    text(82,43,'To open, aim the top plate for its large dot and slide it out.')
    text(82,49,'To close, aim the highest plate still away from home for')
    text(82,55,'its tall plus. All tall pluses line up when fully assembled.')
    text(82,64,'Read the small symbol in the next gap toward the target.',3.96,True)
    text(82,71,'Is that large mark centred on the plate below? If yes,')
    text(82,77,'cross the gap. Otherwise make that mark the new target')
    text(82,83,'and repeat one plate lower. The bottom slides straight')
    text(82,89,'to its target. Start again at the top after each move.')
    text(13,77,'Ticks are 6 mm apart.',3.7,True,teal)
    text(13,83,'The small symbols live')
    text(13,89,'between ticks.')
    rule(13,96,197,96)
    text(13,105,'For unmarked prints',5.2,True)
    text(13,112,'Print at actual size. Measure the 50 mm line. Cut one pair per plate and centre the labels on the two flat')
    text(13,118,'ends, pin up. The large dot goes toward the open groove mouth. The tall plus goes toward the solid end.')
    text(13,124,'Use the bottom two pairs on the stand. Keep the labels inside each face and clear of the sliding joints.')
    for m,centres in [(3,(31,70)),(5,(121,172))]:
        text(centres[0]-3*m-9,136,f'{m} sections   /   {18+6*m} mm faces',4,True,teal)
        part = MarkedCross(m)
        for i,cx in enumerate(centres):
            for j in range(6):
                face(part,cx,140+17.8*j,bool(i))
            stand(part,cx,250,6)
            stand(part,cx,258.5,14)
    rule(13,276,197,276)
    text(13,283,'lukacslacko.github.io/exp_puzzle/#motion',3.5,True,teal)
    text(137,283,'Six plates of each size   /   MIT',3.5)
    return '\n'.join(commands).encode('ascii')


def pdf(content):
    objects = [
        b'<< /Type /Catalog /Pages 2 0 R >>',
        b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
        b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595.275591 841.889764] '
        b'/Resources << /Font << /F1 4 0 R /F2 5 0 R >> >> /Contents 6 0 R >>',
        b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',
        b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>',
        b'<< /Length %d >>\nstream\n'%len(content) + content + b'\nendstream'
    ]
    data = bytearray(b'%PDF-1.4\n')
    offsets = ['0000000000 65535 f ']
    for index,body in enumerate(objects,1):
        offsets.append(f'{len(data):010d} 00000 n ')
        data.extend(b'%d 0 obj\n'%index + body + b'\nendobj\n')
    xref = len(data)
    n = len(offsets)
    data.extend((f'xref\n0 {n}\n'+'\n'.join(offsets)+
                 f'\ntrailer\n<< /Size {n} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n').encode())
    return bytes(data)


if __name__ == '__main__':
    Path('docs/files/end-marks.pdf').write_bytes(pdf(sheet()))
