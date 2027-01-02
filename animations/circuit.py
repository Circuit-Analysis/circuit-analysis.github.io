"""Circuit drawings for the animations, in the style of the book's figures.

Parts are drawn between two points, and keep those points as .a and .b:

    vs = source([0, 0], [0, 3], 'V_S', r'21~\text{V}', side=LEFT)
    r1 = resistor([0, 3], [3, 3], 'R_1', r'6~\Omega', side=UP)

A source has its minus sign at the first point and its plus sign at the second.
side is where the label goes. Each part has .body (the symbol) and .label.
"""
from manim import *

SYMBOL = 1.0        # Length of a symbol, without its leads
LINE = 3


def _point(p):
    return np.array([p[0], p[1], 0.0])


def wire(*points, color=WHITE):
    line = VMobject(stroke_color=color, stroke_width=LINE)
    return line.set_points_as_corners([_point(p) for p in points])


def _label(name, value, size):
    lines = [MathTex(t, font_size=size) for t in (name, value) if t]
    return VGroup(*lines).arrange(DOWN, buff=0.12)


def _part(a, b, symbol, name, value, side, size, buff):
    """Join a symbol, drawn along the x axis, to both points with leads."""
    a, b = _point(a), _point(b)
    along = (b - a)/np.linalg.norm(b - a)
    middle = (a + b)/2
    symbol.rotate(angle_of_vector(along), about_point=ORIGIN).shift(middle)
    half = symbol.half*along
    part = VGroup(wire(a, middle - half), symbol, wire(middle + half, b))
    part.a, part.b, part.along, part.middle, part.body = a, b, along, middle, symbol
    part.label = _label(name, value, size)
    if len(part.label):
        part.label.next_to(symbol, side, buff=buff)
        part.add(part.label)
    return part


def resistor(a, b, name='', value='', side=UP, size=34, buff=0.2):
    xs = np.linspace(-SYMBOL/2, SYMBOL/2, 13)
    ys = [0] + [0.17*(-1)**i for i in range(6)] + [0]
    points = [(xs[0], 0)] + [(xs[2*i + 1], ys[i + 1]) for i in range(6)] + [(xs[-1], 0)]
    symbol = VGroup(wire(*points))
    symbol.half = SYMBOL/2
    return _part(a, b, symbol, name, value, side, size, buff)


def box(a, b, name='', value='', side=UP, size=34, buff=0.2):
    """A resistor drawn as a plain box."""
    symbol = VGroup(Rectangle(width=SYMBOL, height=0.36, color=WHITE, stroke_width=LINE))
    symbol.half = SYMBOL/2
    return _part(a, b, symbol, name, value, side, size, buff)


def _outline(dependent, r):
    """A circle, or a diamond for a dependent source."""
    if dependent:
        return Square(side_length=r*1.55, color=WHITE, stroke_width=LINE).rotate(PI/4)
    return Circle(radius=r, color=WHITE, stroke_width=LINE)


def source(a, b, name='', value='', side=LEFT, size=34, buff=0.2, dependent=False):
    """A voltage source, positive at b."""
    r = 0.46 if dependent else 0.42
    sign = dict(stroke_width=LINE)
    symbol = VGroup(_outline(dependent, r),
                    Line([0.1, 0, 0], [0.3, 0, 0], **sign), Line([0.2, -0.1, 0], [0.2, 0.1, 0], **sign),
                    Line([-0.2, -0.1, 0], [-0.2, 0.1, 0], **sign))
    symbol.half = r if not dependent else r*1.55/np.sqrt(2)
    return _part(a, b, symbol, name, value, side, size, buff)


def polarity(part, side, color=WHITE, flip=False, distance=0.3):
    """Plus and minus signs beside a part, with the plus at its first point."""
    offset = (-1 if flip else 1)*part.along*0.55
    plus = MathTex('+', font_size=34, color=color).move_to(part.middle - offset + distance*side)
    minus = MathTex('-', font_size=34, color=color).move_to(part.middle + offset + distance*side)
    return VGroup(plus, minus)


def current_arrow(part, name, side, reverse=False, at=0.14, size=34, color=WHITE):
    """A labeled arrowhead on the lead of a part, pointing from a to b unless reversed."""
    where = part.a + at*(part.b - part.a)
    head = Triangle(color=color, fill_opacity=1, stroke_width=0).scale(0.13)
    head.rotate(angle_of_vector(-part.along if reverse else part.along) - PI/2).move_to(where)
    label = MathTex(name, font_size=size, color=color).next_to(head, side, buff=0.12)
    arrow = VGroup(head, label)
    arrow.head, arrow.label = head, label
    return arrow


def mesh_current(center, name, color, radius=0.55, clockwise=True, size=40):
    """A round arrow inside a mesh, with the name of its current."""
    start, angle = (-120*DEGREES, -300*DEGREES) if clockwise else (-60*DEGREES, 300*DEGREES)
    arc = Arc(radius=radius, start_angle=start, angle=angle, color=color, stroke_width=4)
    arc.add_tip(tip_length=0.2, tip_width=0.2)
    label = MathTex(name, font_size=size, color=color)
    mesh = VGroup(arc, label).shift(_point(center))
    mesh.arc, mesh.label = arc, label
    return mesh


def node(at, name='', side=UP, size=36, color=WHITE):
    dot = Dot(_point(at), radius=0.08, color=color)
    mark = VGroup(dot)
    if name:
        mark.add(MathTex(name, font_size=size, color=color).next_to(dot, side, buff=0.12))
    return mark


def ground(at):
    """A ground symbol hanging from a point."""
    top = _point(at)
    lines = [Line(top, top + 0.25*DOWN, stroke_width=LINE)]
    for i, half in enumerate((0.25, 0.16, 0.07)):
        y = top + (0.25 + 0.1*i)*DOWN
        lines.append(Line(y + half*LEFT, y + half*RIGHT, stroke_width=LINE))
    return VGroup(*lines)


def current_source(a, b, name='', value='', side=RIGHT, size=34, buff=0.2, dependent=False):
    """A current source, with its arrow pointing from a to b."""
    r = 0.46 if dependent else 0.42
    shaft = Line([-0.24, 0, 0], [0.1, 0, 0], stroke_width=LINE)
    head = Triangle(color=WHITE, fill_opacity=1, stroke_width=0).scale(0.11).rotate(-PI/2)
    symbol = VGroup(_outline(dependent, r), shaft, head.move_to([0.17, 0, 0]))
    symbol.half = r if not dependent else r*1.55/np.sqrt(2)
    return _part(a, b, symbol, name, value, side, size, buff)


def loop_path(*points, color=YELLOW_C):
    """A dashed path through the points, with an arrow at its end."""
    line = VMobject().set_points_as_corners([_point(p) for p in points])
    dashes = DashedVMobject(line, num_dashes=int(line.get_arc_length()/0.2), color=color)
    dashes.set_stroke(color, 4)
    end, before = _point(points[-1]), _point(points[-2])
    head = Triangle(color=color, fill_opacity=1, stroke_width=0).scale(0.15)
    head.rotate(angle_of_vector(end - before) - PI/2).move_to(end)
    return VGroup(dashes, head)


def opamp(at, height=1.7):
    """An op-amp centered on a point, with its inputs on the left and the minus input on top.

    The ends of its inputs and output are .minus, .plus and .out.
    """
    at, h, w = _point(at), height/2, height*0.43
    body = Polygon(at + [-w, h, 0], at + [-w, -h, 0], at + [w, 0, 0], color=WHITE, stroke_width=LINE)
    amp = VGroup(body)
    amp.minus, amp.plus, amp.out = at + [-w, h/2, 0], at + [-w, -h/2, 0], at + [w, 0, 0]
    for tex, end in (('-', amp.minus), ('+', amp.plus)):
        amp.add(MathTex(tex, font_size=34).move_to(end + 0.25*RIGHT))
    return amp


def battery(a, b, name='', value='', side=LEFT, size=34, buff=0.2):
    """A battery, positive at b, where the longer line is."""
    plates = [Line([x, -half, 0], [x, half, 0], stroke_width=LINE)
              for x, half in ((-0.24, 0.18), (-0.08, 0.36), (0.08, 0.18), (0.24, 0.36))]
    symbol = VGroup(*plates)
    symbol.half = 0.24
    return _part(a, b, symbol, name, value, side, size, buff)


def shorted(part, color=WHITE):
    """What is left of a voltage source that is switched off: a plain wire."""
    ends = [part.middle + s*0.45*part.along for s in (-1, 1)]
    return VGroup(wire(part.a, part.b, color=color), *[Dot(p, radius=0.07, color=color) for p in ends])


def opened(part, color=WHITE):
    """What is left of a current source that is switched off: a gap."""
    ends = [part.middle + s*0.45*part.along for s in (-1, 1)]
    return VGroup(wire(part.a, ends[0], color=color), wire(ends[1], part.b, color=color),
                  *[Dot(p, radius=0.07, color=color) for p in ends])
