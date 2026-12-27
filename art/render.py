"""Run from the root with blender -b --factory-startup -P art/render.py."""
from pathlib import Path
import math
import bpy
from mathutils import Vector

def color(s):
    return tuple(((int(s[i:i+2],16)/255+.055)/1.055)**2.4 for i in [0,2,4])+(1,)

def material(s):
    mat = bpy.data.materials.new(s)
    mat.diffuse_color = color(s)
    mat.use_nodes = True
    b = mat.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = mat.diffuse_color
    b.inputs['Roughness'].default_value = .38
    return mat

def start():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.world = bpy.data.worlds.new('Studio')
    s.world.color = (.62,.68,.77)
    s.render.engine='CYCLES'
    s.cycles.samples=24
    s.cycles.use_denoising=True
    s.render.resolution_percentage=100
    s.render.image_settings.file_format='PNG'
    s.render.film_transparent=True
    s.view_settings.view_transform='AgX'
    s.view_settings.look='AgX - Medium High Contrast'
    bpy.ops.object.camera_add()
    s.camera=bpy.context.object
    s.camera.data.type='ORTHO'
    s.camera.data.clip_end=2000
    def lamp(p, power, size, tint):
        bpy.ops.object.light_add(type='AREA',location=p)
        l=bpy.context.object
        l.data.energy=power
        l.data.shape='DISK'
        l.data.size=size
        l.data.color=tint
        l.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler()
    lamp((65,-120,205),680000,125,(1,.91,.80))
    lamp((-150,60,125),520000,105,(.84,.93,1))
    lamp((60,180,90),340000,95,(1,.96,.93))
    return s

def part(stem, paint, pos, rot, centre=True, bevel=.34):
    path=Path('docs/files')/(stem+'.stl')
    bpy.ops.wm.stl_import(filepath=str(path.absolute()))
    o=bpy.context.object
    if centre:
        bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY',center='BOUNDS')
    o.location=pos
    o.rotation_euler=[math.radians(a) for a in rot]
    o.data.materials.append(material(paint))
    if bevel:
        b=o.modifiers.new('Edge highlights','BEVEL')
        b.width=bevel
        b.segments=4
        b.harden_normals=True
        o.modifiers.new('Face normals','WEIGHTED_NORMAL')
    return o

def shot(name, w,h, size, eye, focus):
    s=bpy.context.scene
    c=s.camera
    c.location=Vector(eye)+Vector(focus)
    c.rotation_euler=(-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    c.data.ortho_scale=size
    s.render.resolution_x=w
    s.render.resolution_y=h
    s.render.filepath=str(Path('docs/img',name+'.png').absolute())
    bpy.ops.render.render(write_still=True)

palette=['163943','137984','21b4aa','f9c047','ff703d','d73c38','71366e']

def ink(obj, base=False, dark=False):
    # The contrasting paint is on the actual floors of the engravings.
    obj.data.materials.append(material('182e38' if dark else 'fff8db'))
    for face in obj.data.polygons:
        if any(abs(abs(face.center[i])-39.9)<.001 and abs(face.normal[i])>.99
               for i in ([0,1] if base else [1])):
            face.material_index=1


def cross():
    def stack(stations):
        start()
        ink(part('cross-stand',palette[0],(0,0,-7),(0,0,0),bevel=.15),base=True)
        for i,q in enumerate(stations):
            d = math.radians(i*90)
            pos = ((6*q-9)*round(math.cos(d)),(6*q-9)*round(math.sin(d)),8*(i+1)-7.25)
            ink(part('cross-plate',palette[i+1],pos,(0,-90,i*90),bevel=.14),dark=i in (1,2,3))
    stack([0]*5)
    shot('cross',1300,1060,144,(176,-230,105),(0,0,11))
    stack([3,0,1,0])
    shot('cross-choice',1300,990,147,(149,-230,61),(0,0,7))
    start()
    ink(part('cross-plate',palette[3],(-23,-10,0),(0,90,0),bevel=.14),dark=True)
    ink(part('cross-plate',palette[2],(23,10,9),(0,-90,0),bevel=.14),dark=True)
    shot('pair',1280,950,142,(120,-160,224),(0,0,5))


def short_return():
    start()
    ink(part('cross-stand',palette[0],(0,0,-7),(0,0,0),bevel=.13),base=True)
    for i,q in enumerate([3,.5,1,0]):
        d = math.radians(i*90)
        pos = ((6*q-9)*round(math.cos(d)),(6*q-9)*round(math.sin(d)),8*(i+1)-7.25)
        ink(part('short-3-plate',palette[i+1],pos,(0,-90,i*90),bevel=.12),dark=i in (1,2,3))
    shot('short-choice',1300,990,147,(149,-230,61),(0,0,7))
    start()
    for i,prefix in enumerate(['cross','short-3']):
        o=part(prefix+'-plate',palette[1+2*i],(0,(-1 if i else 1)*22,-6),
               (0,90,90),bevel=.15)
        ink(o,dark=bool(i))
        # Give the square-walled tracks readable contrast at a high angle.
        o.data.materials.append(material('085662' if not i else 'c54d28'))
        for face in o.data.polygons:
            if abs(face.center[0]-4.4)<.001 and face.normal[0]<-.99:
                face.material_index=2
    shot('short-tracks',1200,1190,102,(0,-59,356),(0,0,-4))


def fan():
    for gap,count,name in [(0,5,'fan'),(23,3,'open')]:
        start()
        part('fan-stand',palette[0],(0,0,-9.5),(0,0,0),bevel=.23)
        for i in range(count):
            angle=180*(i%2)-12
            a=math.radians(angle)
            x,y=40.044037, -5.77733
            part('fan-blade',palette[i+1],
                 ((48 if i%2 else -48)+x*math.cos(a)-y*math.sin(a),
                  x*math.sin(a)+y*math.cos(a), (8.4+gap)*(i+1)-9.9),
                 (180,0,angle),bevel=.21)
        if gap:
            shot(name,1100,1100,194,(120,-240,120),(0,0,35))
        else:
            shot(name,1300,1120,199,(-132,-220,190),(0,0,13))


def mono():
    start()
    part('mono',palette[0],(19,0,-7.25),(0,-90,0))
    for i in range(1,5):
        d=math.radians(90*i)
        part('mono',palette[i],(-9*round(math.cos(d)),-9*round(math.sin(d)),8*i-7.25),(0,-90,90*i))
    shot('mono',1300,1060,179,(157,-259,176),(3,0,9))
    start()
    part('mono',palette[1],(0,0,0),(0,90,0))
    part('mono',palette[3],(55,0,0),(0,-90,0))
    shot('key',1200,1000,164,(90,-140,260),(28,0,0))


def staircase():
    start()
    part('stair-stand',palette[0],(26,28,-3),(0,0,0))
    for i in range(1,7):
        a,b=i*6+9,i*6+22.5
        if i%2:
            part('stair-x',palette[i],(a,b,8*i-4.9),(0,90,0),bevel=.22)
        else:
            part('stair-y',palette[i],(b,a,8*i-4.9),(-90,0,0),bevel=.22)
    shot('stairs',1300,1060,161,(210,-230,160),(37,38,19))
    start()
    part('stair-x',palette[4],(0,0,0),(0,90,0),bevel=.22)
    part('stair-y',palette[2],(55,0,0),(90,0,90),bevel=.22)
    shot('stair-pair',1160,990,151,(95,-150,210),(27,0,0))


def scale():
    start()
    part('scale-3-stand',palette[0],(0,0,-7),(0,0,0),bevel=.22)
    for i in range(4):
        d = math.radians(i*90)
        part('scale-3-plate',palette[i+1],(-27*round(math.cos(d)),-27*round(math.sin(d)),8*(i+1)-7.25),(0,-90,i*90),bevel=.24)
    shot('scale',1420,1140,219,(117,-205,234),(0,0,10))
    start()
    # Undersides at a common scale. Align on the short direction.
    for i,(dx,dy) in enumerate([(0,-96),(0,-53),(0,7),(0,105)]):
        part('scale-%d-plate'%(i+1),palette[i+1],(0,dy,0),(0,90,90),bevel=.26)
    shot('tracks',1230,1300,341,(14,-91,435),(0,25,0))


def stride():
    def case():
        part('stride-case',palette[0],(7.5,-2.5,6.25),(0,-90,0),bevel=.22)

    def sliders(x=0,b=0,y=-8,lift=0):
        part('stride-A','f6b640',(x,y-18,3),(0,0,0),bevel=.22)
        part('stride-B','e24931',(b,-16,10+lift),(0,-90,0),bevel=.21)

    def stack(p,space=12):
        part('stride-head','218d78',(12,p[0],-4),(-90,0,0),bevel=.22)
        for j,t in enumerate(p[1:],1):
            z=-6.5-space*j
            if j%2:
                part('stride-X','1ba4a6',(t,12,z),(0,90,0),bevel=.2)
            else:
                part('stride-Y','3271a4',(12,t,z),(-90,0,0),bevel=.2)

    start()
    case()
    sliders(21,25,4)
    stack([4,8,12])
    shot('stride',1380,1120,175,(177,-240,144),(11,-1,-9))
    start()
    sliders(2,2,8,20)
    stack([8,12],26)
    shot('stride-open',1180,1240,148,(174,-281,173),(7,1,-1))


def bands():
    start()
    part('bands-small-stand',palette[0],(0,0,-7),(0,0,0),bevel=.22)
    for i,offset in enumerate((-18,0,-18)):
        d=math.radians(i*90)
        part('bands-small-plate',palette[i+1],
             (offset*round(math.cos(d)),offset*round(math.sin(d)),8*(i+1)-7.825),
             (0,-90,i*90),bevel=.2)
    shot('bands',1330,1030,177,(152,-235,190),(0,0,6))
    start()
    part('bands-plate','e57a46',(0,0,-7),(0,90,90),bevel=.13)
    # The long axis is horizontal. The dark channels are the underside.
    shot('bands-track',1500,925,274,(15,-130,430),(0,0,-5))
    start()
    part('bands-small-plate',palette[2],(-32,0,-5),(0,90,0),bevel=.2)
    part('bands-small-plate',palette[3],(32,0,4),(0,-90,0),bevel=.2)
    shot('bands-pair',1160,990,187,(151,-190,321),(0,0,0))


def selector():
    start()
    part('selector-stand',palette[0],(0,0,-7),(0,0,0),bevel=.23)
    for i in range(4):
        d=math.radians(i*90)
        part('selector-plate',palette[i+1],
             (3*round(math.cos(d)),3*round(math.sin(d)),8*(i+1)-7.825),
             (0,-90,i*90),bevel=.17)
    shot('selector',1340,1050,239,(145,-207,160),(0,0,9))

    def underside(stem,intervals):
        start()
        p=part(stem+'-plate','bae3d9',(0,0,0),(0,90,90),bevel=.12)
        # Tint the actual roofs of the channels in this illustration.
        for color in ('116a7a','de6330','675595','9e413d')[:len(intervals)]:
            p.data.materials.append(material(color))
        for f in p.data.polygons:
            if abs(f.center.x-4.075)<.005 and f.normal.x<-.99:
                for i,(lo,hi) in enumerate(intervals,1):
                    if lo-1.6<=-f.center.y<=hi+1.6:
                        f.material_index=i

    underside('selector',[(-30,-21),(-16.5,-1.5),(3,30)])
    shot('selector-tracks',1450,820,171,(0,-58,430),(0,0,0))
    underside('selector-4',[(-52,-43.75),(-40.25,-26.5),(-23,1.75),(5.25,52)])
    shot('selector-four',1540,877,265,(0,-79,465),(0,0,0))


def identical():
    def put(i,x=3,lift=0):
        d=math.radians(i*90)
        return part('identical',palette[i],
                    (x*round(math.cos(d)),x*round(math.sin(d)),9*i-7.75+lift),
                    (0,-90,i*90),bevel=.16)
    start()
    put(0,42)
    for i in range(1,5):
        put(i)
    shot('identical',1370,1100,312,(133,-225,159),(11,0,9))

    start()
    put(0,42)
    put(1,-16.5,50)
    # The second set of rails also engages copy zero.
    put(2,-16.5,91)
    shot('identical-start',1240,1210,333,(-191,-242,155),(19,-7,44))

    start()
    p=part('identical','aecfcb',(-41,0,0),(0,90,0),bevel=.16)
    for paint in ('116a7a','de6330','675595','9e413d'):
        p.data.materials.append(material(paint))
    for f in p.data.polygons:
        if f.normal.x>-.98:
            continue
        if abs(f.center.x-4.65)<.005 and f.center.y>-35:
            for i,(lo,hi) in enumerate([(-30,-21),(-16.5,-1.5),(3,30)],1):
                if lo-1.6<=-f.center.y<=hi+1.6:
                    f.material_index=i
        if -48<f.center.y<-35 and f.center.x>0:
            f.material_index=4
    part('identical','eeb04b',(57,0,0),(0,-90,0),bevel=.16)
    shot('identical-pair',1360,1120,283,(87,-141,390),(10,0,-3))

    bar_sample()


def bar_sample():
    start()
    part('sample-socket','197d81',(0,-42,0),(0,-90,0),bevel=.14)
    part('sample-bar','eeb04b',(-49,-42,-3.5),(0,-90,90),bevel=.15)
    shot('sample-bar',1180,720,102,(-179,-315,154),(-23.5,-42,-1.5))


def orders():
    start()
    part('order-X-L','21af9f',(-23,0,0),(0,-90,0),bevel=.13)
    part('order-X-P','ed9935',(23,0,0),(0,-90,0),bevel=.13)
    shot('orders',1290,1040,111,(63,-135,373),(0,0,0))

    start()
    # LLPL from the input upwards. The bottom recess is unused.
    part('order-head-L','21af9f',(12,0,-4),(-90,0,0),bevel=.19)
    for j,(axis,letter,offset) in enumerate((('X','P',0),('Y','L',.1875),('X','L',1.5),('Y','L',12)),1):
        paint='ed9935' if letter=='P' else '21af9f' if j<4 else '354e60'
        pt=(offset,12) if axis=='X' else (12,offset)
        part('order-'+axis+'-'+letter,paint,(*pt,-6.5-25*j),
             (0,90,0) if axis=='X' else (-90,0,0),bevel=.17)
    shot('order-stack',1040,1270,177,(275,-255,119),(9,9,-53))


if __name__ == '__main__':
    import sys
    if 'short' in sys.argv:
        short_return()
    elif 'order' in sys.argv:
        orders()
    elif 'bar-sample' in sys.argv:
        bar_sample()
    elif 'identical' in sys.argv:
        identical()
    elif 'selector' in sys.argv:
        selector()
    elif 'bands' in sys.argv:
        bands()
    elif 'stride' in sys.argv:
        stride()
    elif 'scale' in sys.argv:
        scale()
    elif 'stair' in sys.argv:
        staircase()
    elif 'mono' in sys.argv:
        mono()
    elif 'fan' in sys.argv:
        fan()
    else:
        cross()
