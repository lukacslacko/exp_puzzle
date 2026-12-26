"""Small fit samples cut directly from the two crossed-plate designs."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from .cross import Cross
from .solid import block,write
from .check import check_sweep


def samples(p):
    crop=block((-8,8),(p.rail-5.5,p.rail+5.5),(-21,1))
    rail=(p.plate ^ crop).translate((0,-p.rail,0))
    foot=(p.base ^ crop).translate((0,-p.rail,8))
    # Start clear of the receiver and pass completely through.
    for receiver in (rail,foot):
        check_sweep(rail.translate((-20,0,16)),(40,0,0),receiver,'sample')
        assert (rail.translate((0,.6,16))^receiver).volume()>0.1
    return rail,foot


def main():
    Path("docs/files/fit").mkdir(parents=True,exist_ok=True)
    rail,foot=samples(Cross())
    second=samples(Cross(5))
    for a,b in zip((rail,foot),second):
        assert (a-b).volume()+(b-a).volume()<1e-8
    write(rail,'fit/runner',(0,90,0))
    write(foot,'fit/socket')
    folder=Path('docs/files')
    with ZipFile(folder/'fit.zip','w') as archive:
        for path in [Path('LICENSE'), Path('FIT.md'),folder/'fit/runner.stl',folder/'fit/socket.stl']:
            info=ZipInfo('fit/'+path.name,(2026,1,1,0,0,0))
            info.compress_type=ZIP_DEFLATED
            info.external_attr=0o100644<<16
            archive.writestr(info,path.read_bytes())
    with ZipFile(folder/'fit.zip') as archive:
        assert archive.testzip() is None


if __name__=='__main__':
    main()
