"""Optional local Bambu Studio check. No network, printer or output uploads."""
import json
from pathlib import Path
import subprocess

app=Path('/Applications/BambuStudio.app/Contents')
studio=app/'MacOS/BambuStudio'
profiles=app/'Resources/profiles/BBL'
out=Path('work/bambu').resolve()
out.mkdir(parents=True,exist_ok=True)
(out/'config').mkdir(exist_ok=True)


def profile(kind,name):
    own=json.loads((profiles/kind/(name+'.json')).read_text())
    parent=own.pop('inherits',None)
    return (profile(kind,parent) if parent else {}) | own


def prepare():
    # The CLI consumes resolved profiles. Loading the leaf alone can silently
    # select defaults (e.g. 0.20 layers despite the 0.16 print preset name).
    for kind,name in [('machine','Bambu Lab A1 0.4 nozzle'),('process','0.16mm Optimal @BBL A1'),
                      ('filament','Bambu PLA Basic @BBL A1')]:
        settings=profile(kind,name)
        if kind=='process':
            settings.update(enable_support='1',brim_type='outer_only',brim_width='4')
        (out/(kind+'.json')).write_text(json.dumps(settings))


def check(src):
    target=out/src.stem
    target.mkdir(exist_ok=True)
    arrange='1'
    if src.name in ('scale-4-stand.stl','bands-stand.stl','bands-plate.stl',
                     'selector-4-stand.stl','selector-4-plate.stl'):
        # Centre large parts explicitly on the A1. Check both axes
        # of the stands and the long axis of the upright plate.
        import trimesh
        item=trimesh.load(src)
        item.apply_translation([128-item.bounds[:,i].mean() for i in (0,1)]+[0])
        src=target/src.name
        item.export(src)
        triangle_count=len(item.faces)
        arrange='0'
    args=[studio,'--datadir',out/'config','--load-settings',f"{out/'machine.json'};{out/'process.json'}",
          '--load-filaments',out/'filament.json','--arrange',arrange,'--slice','0',
          '--outputdir',target,src.resolve()]
    with (target/'slicer.log').open('w') as stream:
        run=subprocess.run(args,stdout=stream,stderr=subprocess.STDOUT,cwd=target,timeout=120)
    data=json.loads((target/'result.json').read_text())
    assert run.returncode==data['return_code']==0,data['error_string']
    assert abs(data['layer_height']-.16)<1e-5,data['layer_height']
    item=data['sliced_plates'][0]
    if arrange=='1':
        assert item['objects'][0]['name']==src.name
    else:
        # Without auto-arrangement Studio omits the object list.
        # Verify the source triangle count and centred extrusion extent.
        import re
        assert item['triangle_count']==triangle_count
        lines=(target/'plate_1.gcode').read_text().splitlines()
        for axis in ('Y' if src.name.endswith('-plate.stl') else 'XY'):
            coord=[float(m[1]) for line in lines if line.startswith('G1 X')
                   and ' Y' in line and ' E' in line
                   and (m:=re.search(axis+r'(-?[0-9.]+)',line))]
            assert 1<min(coord)<7 and 249<max(coord)<255
    assert (target/'plate_1.gcode').stat().st_size>10000
    print(src.name,round(item['total_predication']/60,1),'min',
          item['filaments'][0]['total_used_g'],'g',item['warning_message'],flush=True)


if __name__=='__main__':
    prepare()
    for path in sorted(Path('docs/files').rglob('*.stl')):
        check(path)
