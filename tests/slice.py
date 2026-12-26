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
    args=[studio,'--datadir',out/'config','--load-settings',f"{out/'machine.json'};{out/'process.json'}",
          '--load-filaments',out/'filament.json','--arrange','1','--slice','0',
          '--outputdir',target,src.resolve()]
    with (target/'slicer.log').open('w') as stream:
        run=subprocess.run(args,stdout=stream,stderr=subprocess.STDOUT,cwd=target,timeout=120)
    data=json.loads((target/'result.json').read_text())
    assert run.returncode==data['return_code']==0,data['error_string']
    assert abs(data['layer_height']-.16)<1e-5,data['layer_height']
    item=data['sliced_plates'][0]
    assert item['objects'][0]['name']==src.name
    assert (target/'plate_1.gcode').stat().st_size>10000
    print(src.name,round(item['total_predication']/60,1),'min',
          item['filaments'][0]['total_used_g'],'g',item['warning_message'],flush=True)


if __name__=='__main__':
    prepare()
    for path in sorted(Path('docs/files').rglob('*.stl')):
        check(path)
