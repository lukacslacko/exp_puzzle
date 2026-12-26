"""Solid helpers. All coordinates in mm, right handed, Z up."""
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold as M


def block(x, y, z):
    p = (x, y, z)
    return M.cube([b-a for a,b in p]).translate([a for a,b in p])


def profile_yz(loop, x):
    return CrossSection(loop).extrude(x[1]-x[0]).transform(
        [[0,0,1,x[0]], [1,0,0,0], [0,1,0,0]])


def arrays(solid):
    obj = solid.to_mesh64()
    return np.asarray(obj.vert_properties[:, :3]), np.asarray(obj.tri_verts)


def checked(solid):
    assert len(solid.decompose()) == 1, solid.status()
    mesh = trimesh.Trimesh(*arrays(solid))
    assert mesh.is_volume and mesh.body_count == 1 and mesh.is_watertight
    return mesh


def write(solid, stem, print_rotation=(0,0,0)):
    folder = Path('docs/files')
    mesh = checked(solid.rotate(print_rotation))
    mesh.apply_translation(-mesh.bounds[0])
    path = folder / (stem + '.stl')
    mesh.export(path)
    copy = trimesh.load(str(path))
    assert copy.is_volume and copy.body_count == 1 and copy.is_watertight
    print(path, 'bounds', np.round(copy.extents, 3), 'cm³', round(copy.volume/1000, 2))
