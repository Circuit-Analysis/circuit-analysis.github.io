"""Draw a loop current that follows any closed path of circuit elements.

schemdraw's own LoopCurrent draws an oval between exactly four elements. Use
LoopPath for loops with other shapes, such as the super-loops in chapter 7:

    d += LoopPath([R1, R2, R3, LineB, Vs]).label('$I_1$').color('red')
"""
import math

from schemdraw.elements import Element
from schemdraw.drawing_stack import push_element
from schemdraw.segments import Segment


def _corners(elements):
    """Corner points of the path, from elements listed in order around it."""
    sides = []
    for elm in elements:
        (x1, y1), (x2, y2) = elm.absanchors['start'], elm.absanchors['end']
        if math.isclose(x1, x2, abs_tol=1e-6):
            side = ('v', x1)
        elif math.isclose(y1, y2, abs_tol=1e-6):
            side = ('h', y1)
        else:
            raise ValueError('LoopPath elements must be horizontal or vertical')
        if sides and sides[-1][0] == side[0]:
            if math.isclose(sides[-1][1], side[1], abs_tol=1e-6):
                continue    # Carries on along the same side
            raise ValueError('LoopPath is missing an element between two parallel sides')
        sides.append(side)
    if len(sides) > 1 and sides[0] == sides[-1]:
        sides.pop()
    if len(sides) < 4 or sides[0][0] == sides[-1][0]:
        raise ValueError('LoopPath elements do not make a closed path')
    return [(b[1], a[1]) if a[0] == 'h' else (a[1], b[1])
            for a, b in zip(sides, sides[1:] + sides[:1])]


def _inset(pts, pads):
    """Move each side of a right-angled path inwards by its own pad."""
    n = len(pts)
    area = sum(pts[i][0]*pts[(i+1) % n][1] - pts[(i+1) % n][0]*pts[i][1] for i in range(n))
    turn = 1 if area > 0 else -1
    moved = []
    for i, (x, y) in enumerate(pts):
        for (ax, ay), (bx, by), pad in ((pts[i-1], pts[i], pads[i]),
                                        (pts[i], pts[(i+1) % n], pads[(i+1) % n])):
            length = math.hypot(bx-ax, by-ay)
            x -= turn*pad*(by-ay)/length
            y += turn*pad*(bx-ax)/length
        moved.append((x, y))
    return moved, turn


def _towards(a, b, dist):
    length = math.dist(a, b)
    return (a[0] + (b[0]-a[0])*dist/length, a[1] + (b[1]-a[1])*dist/length)


class LoopPath(Element):
    """Loop current that follows its elements, however many there are.

    Args:
        elm_list: elements around the loop, in order. Name at least one
            element on each side of the path.
        direction: 'cw' or 'ccw'
        pad: distance from the elements to the path, or a list with one
            distance for each side, starting with the first element's side
        side: which side has the gap for the label (0 is the first element's
            side). The longest side by default.
        pos: where the gap is along that side, clockwise from 0 to 1
        gap: size of the gap
        radius: corner radius
    """
    _element_defaults = {
        'lblloc': 'gap',
        'lblofst': 0,
        'lblalign': ('center', 'center'),
        'theta': 0,
    }

    def __init__(self, elm_list, direction='cw', pad=0.5, side=None, pos=0.5,
                 gap=0.8, radius=0.25, **kwargs):
        super().__init__(**kwargs)
        push_element(None)  # Make sure the elements have been placed
        pts = _corners(elm_list)
        n = len(pts)
        pads = [pad]*n if isinstance(pad, (int, float)) else list(pad)
        if len(pads) != n:
            raise ValueError(f'LoopPath has {n} sides but {len(pads)} pads')
        pts, turn = _inset(pts, pads)
        # Side i runs from corner i-1 to corner i
        if side is None:
            side = max(range(n), key=lambda i: round(math.dist(pts[i-1], pts[i]), 6))
        a, b = pts[side-1], pts[side % n]
        along = pos if turn < 0 else 1 - pos
        mid = (a[0] + (b[0]-a[0])*along, a[1] + (b[1]-a[1])*along)
        loop = [_towards(mid, b, gap/2)]
        for k in range(n):
            i = (side + k) % n
            corner = pts[i]
            before = pts[i-1] if k else mid
            after = pts[(i+1) % n] if k < n-1 else mid
            p, q = _towards(corner, before, radius), _towards(corner, after, radius)
            for s in range(9):
                t = s/8
                loop.append(tuple((1-t)**2*p[j] + 2*t*(1-t)*corner[j] + t*t*q[j] for j in (0, 1)))
        loop.append(_towards(mid, a, gap/2))
        if (turn < 0) != (direction == 'cw'):
            loop.reverse()
        self.segments.append(Segment(loop, arrow='->'))
        self.anchors['gap'] = mid
        self._userparams['at'] = (0, 0)
