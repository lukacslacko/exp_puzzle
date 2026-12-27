"""Check the grooves on both sides of each exported STL in print coordinates."""
from pathlib import Path
import sys
import numpy as np
import trimesh
from manifold3d import CrossSection as CS

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from puzzle.cross import MarkedCross, ShortCross


def mesh(stem):
    part = trimesh.load('docs/files/' + stem + '.stl')
    assert part.is_volume and part.is_watertight and part.body_count == 1
    return part.triangles


def floor(triangles, axis, extent, far):
    """Take the flat bottoms of the 0.6 mm recesses."""
    y = extent - .6 if far else .6
    flat = np.all(np.abs(triangles[:, :, axis] - y) < 1e-5, axis=1)
    assert np.any(flat)
    return triangles[flat]


def footprint(x, t):
    points = np.stack((x, t), axis=2)
    det = np.linalg.det(points[:, 1:] - points[:, :1])
    points[det < 0] = points[det < 0, ::-1, :]
    return CS(list(points))


def match(a, b):
    # Symmetric difference area, allowing for single-precision STL coordinates.
    error = (a - b).area() + (b - a).area()
    assert error < .0005, error
    return error


def sample(shape, x, t):
    square = CS.square((.1, .1), center=True).translate((x, t))
    return (shape ^ square).area() > .0099


def check(m, name):
    standard = MarkedCross(m)
    w = standard.width
    stand = mesh(name + '-stand')
    errors = []
    for axis, height in ((0, 14), (1, 6)):
        expected = CS.square((1.6, height)).translate((-.8, 0))
        for far in (False, True):
            tris = floor(stand, axis, 2*w, far)
            stripe = footprint(tris[:, :, 1-axis] - w, tris[:, :, 2])
            errors.append(match(expected, stripe))
    for label, part in ((name, standard), ('short-' + str(m), ShortCross(m))):
        plate = mesh(label + '-plate')
        l, a = part.length, part.a
        expected = part.end_marks ^ CS.square((2*l, 15.55)).translate((-l, 0))
        for far in (False, True):
            tris = floor(plate, 1, 2*w, far)
            # Undo the print rotation. Positive X points away from the mouth.
            face = footprint(l - tris[:, :, 2], 19 - tris[:, :, 0])
            errors.append(match(expected, face))
            # Check the actual symbol at each physical stop against the rule.
            for j in range(m+1):
                x = a - 6*j
                assert sample(face, x, .5) and sample(face, x, 15)
                assert sample(face, x, 7) == (j == 0)
                assert sample(face, x + 1.5, 5.6) == (j == m)
                if j:
                    mid = x + 3
                    assert sample(face, mid, 9.55)
                    assert sample(face, mid + 1.1, 10.55) == bool(j % 2)
                    if j % 2 == 0:
                        assert sample(face, mid + 1.4, 8.3) == bool(part.return_mm)
            assert sample(face, a - 3, 1) == bool(part.return_mm)
    print(m, 'sections, 4 stand stripes and 4 plate ends, largest discrepancy',
          format(max(errors), '.6f'), 'mm²')


if __name__ == '__main__':
    check(3, 'cross')
    check(5, 'five')
