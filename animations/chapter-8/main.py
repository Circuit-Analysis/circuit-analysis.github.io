"""Animations for chapter 8, Nodal Analysis, and its prelude, More Anatomy of a Circuit.

One scene for each section. The first three are for the prelude. See
../book_scene.py for how to render them.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from book_scene import *  # noqa: E402
from circuit import *  # noqa: E402

V, OHM, A = r'~\text{V}', r'~\Omega', r'~\text{A}'

# Each node keeps its color in every scene
NODES = {'A': COLORS['b'], 'B': COLORS['r'], 'C': COLORS['g'], 'D': PURPLE_B}


def node_eq(*tokens, size=36):
    """An equation like eq(), with every node voltage colored, inside fractions too.

    A fraction is one token, such as r'{V_A - V_B \\over R_1}'.
    """
    equation = eq(*tokens, size=size)
    for part, token in zip(equation, tokens):
        if r'\over' in token:
            glyph = 0
            for term in re.findall(r'V_[A-D]|0|-', token.split(r'\over')[0]):
                if term[0] == 'V':
                    part[glyph:glyph + 2].set_color(NODES[term[2]])
                glyph += 2 if term[0] == 'V' else 1
        elif re.fullmatch(r'V_[A-D]', token):
            part.set_color(NODES[token[2]])
    return equation


def boxes_circuit(names):
    """The six-component circuit from the prelude. Names are for components 1 to 6."""
    x0, x1, x2, y0, y1, y2 = -6.1, -3.3, -0.5, -2.5, 0.1, 2.1
    top = (x0 + x2)/2
    ends = [([x0, y0], [x0, y1], LEFT), ([x0, y1], [x1, y1], UP), ([x1, y1], [x2, y1], UP),
            ([x2, y1], [x2, y0], LEFT), ([x1, y1], [x1, y0], LEFT), ([top - 1, y2], [top + 1, y2], UP)]
    c = VGroup()
    c.parts = [box(a, b, name, side=side, size=32) for (a, b, side), name in zip(ends, names)]
    c.wires = VGroup(wire([x0, y1], [x0, y2], [top - 1, y2]), wire([top + 1, y2], [x2, y2], [x2, y1]),
                     wire([x0, y0], [x2, y0]))
    c.ground = ground([x0, y0])
    c.nodes = {'A': node([x0, y1], 'A', LEFT, color=NODES['A']),
               'B': node([x1, y1], 'B', UP, color=NODES['B']),
               'C': node([x2, y1], 'C', RIGHT, color=NODES['C'])}
    # Everything that is part of each node, out to the edges of the components
    half, middle = SYMBOL/2, (y0 + y1)/2
    left, right = (x0 + x1)/2, (x1 + x2)/2
    c.reach = {
        'A': [[[x0, middle + half], [x0, y2], [top - half, y2]], [[x0, y1], [left - half, y1]]],
        'B': [[[left + half, y1], [right - half, y1]], [[x1, y1], [x1, middle + half]]],
        'C': [[[x2, middle + half], [x2, y2], [top + half, y2]], [[x2, y1], [right + half, y1]]],
        '0': [[[x0, middle - half], [x0, y0], [x2, y0], [x2, middle - half]],
              [[x1, y0], [x1, middle - half]]]}
    c.add(*c.parts, c.wires, c.ground)
    return c


def highlight(circuit, name):
    """Thick colored wire over everything that belongs to one node."""
    color = NODES.get(name, GRAY_B)
    return VGroup(*[wire(*path, color=color).set_stroke(width=9) for path in circuit.reach[name]])


class NonReferenceNodes(BookScene):
    def construct(self):
        self.title('Locating Non-reference Nodes')

        c = boxes_circuit([''] * 6)
        self.say('Mesh analysis is built on currents. Nodal analysis is built on the voltages at the nodes. '
                 'So first, we have to find the nodes.', FadeIn(c), run_time=2)
        self.say('A node is where components connect. All of the wire that joins them is part of the node.')
        paths = {name: highlight(c, name) for name in 'ABC0'}
        draw = lambda name: [Create(p) for p in paths[name]]
        self.say('Start here, and follow the wire. It goes up and across, and never goes through a component. '
                 'So all of this is one node. Call it A.', *draw('A'), FadeIn(c.nodes['A']), run_time=3)
        self.say('On the other side of this component is a new node. Call it B.',
                 Indicate(c.parts[1].body, color=COLORS['y']), *draw('B'), FadeIn(c.nodes['B']), run_time=2.5)
        self.say('And on the right is node C. It goes up and across too.',
                 *draw('C'), FadeIn(c.nodes['C']), run_time=2.5)
        zero = MathTex(r'0~\text{V}', font_size=32, color=GRAY_B).next_to(c.ground, RIGHT, buff=0.2)
        self.say('The wire along the bottom is a node as well. The ground symbol makes it the reference node, '
                 'so its voltage is zero.', *draw('0'), FadeIn(zero), run_time=2.5)

        names = VGroup(*[eq(f'{color}:V_{name}', size=56) for name, color in zip('ABC', 'brg')])
        names.arrange(RIGHT, buff=0.8).move_to([3.6, 1.0, 0])
        heading = Tex('Non-reference nodes', font_size=38).next_to(names, UP, buff=0.5)
        self.say('The others are the non-reference nodes. This circuit has three, so it has three node voltages.',
                 FadeIn(heading), *[TransformFromCopy(c.nodes[n][1], m) for n, m in zip('ABC', names)],
                 run_time=2)
        self.say('Each one is measured from ground. These are the unknowns that nodal analysis finds.',
                 Indicate(c.ground, color=COLORS['y']))

        a, b = (node(at, name, side, color=COLORS['y']) for at, name, side in
                (([-6.1, 2.1], 'P', UP), ([-5.5, 0.1], 'Q', DOWN)))
        self.say('Here is a common mistake. Are P and Q two different nodes?', FadeIn(a, scale=2),
                 FadeIn(b, scale=2))
        route = wire([-6.1, 2.1], [-6.1, 0.1], [-5.5, 0.1], color=COLORS['y']).set_stroke(width=9)
        self.say('No. You can get from one to the other without going through a component, '
                 'so they are the same node.', Create(route), run_time=2)
        self.finish()


class ComponentVoltages(BookScene):
    def construct(self):
        self.title('Component Voltages and Node Voltages')

        c = boxes_circuit([f'V_{i}' for i in range(1, 7)])
        signs = VGroup(*[polarity(p, side, distance=0.45, flip=i == 2) for i, (p, side) in
                         enumerate(zip(c.parts, (LEFT, UP, UP, LEFT, LEFT, UP)))])
        self.say('If we know the node voltages, we can find the voltage across any component.',
                 FadeIn(c), FadeIn(signs), *[FadeIn(n) for n in c.nodes.values()], run_time=2)
        rule = VGroup(Tex('The node at the $+$ sign,', font_size=38), Tex('minus the node at the $-$ sign', font_size=38))
        rule.arrange(DOWN, buff=0.2).move_to([3.7, 2.1, 0])
        self.say('There is just one rule. Take the node at the plus sign, and subtract the node at the minus sign.',
                 FadeIn(rule, shift=UP*0.2))

        e = stack(eq('V_2', '=', 'b:V_A', '-', 'r:V_B', size=50),
                  eq('V_4', '=', 'g:V_C', '-', '0', '=', 'g:V_C', size=50),
                  eq('V_1', '=', '0', '-', 'b:V_A', '=', 'b:-V_A', size=50), top=0.6, x=2.6, gap=1.05)

        def look(i):
            return [Indicate(c.parts[i].label, color=COLORS['y'], scale_factor=1.4),
                    Indicate(signs[i], color=COLORS['y'], scale_factor=1.2)]

        self.say('Start with V two. The plus sign is next to node A, and the minus sign is next to node B.',
                 *look(1), Write(e[0][:2]), run_time=2)
        self.say('So V two is V sub A minus V sub B.', TransformFromCopy(c.nodes['A'][1], e[0][2]),
                 FadeIn(e[0][3]), TransformFromCopy(c.nodes['B'][1], e[0][4]))
        self.say('Now V four. The plus sign is next to node C, and the minus sign is next to ground.',
                 *look(3), Write(e[1][:2]), run_time=2)
        self.say('Ground is zero volts, so V four is just V sub C.', Write(e[1][2:]))
        self.say('V one looks the same, but be careful with the signs. Here, the plus sign is next to ground.',
                 *look(0), Write(e[2][:2]), run_time=2)
        self.say('So V one is zero minus V sub A. That is negative V sub A.', Write(e[2][2:]))
        rest = VGroup(*[VGroup(c.parts[i].label, signs[i]) for i in (2, 4, 5)])
        self.say('Three are left: V three, V five and V six. Try them in the quiz in the book.',
                 rest.animate.set_color(COLORS['y']))
        self.finish()


class ComponentCurrents(BookScene):
    def construct(self):
        self.title('Component Currents and Node Voltages')

        c = boxes_circuit([f'R_{i}' for i in range(1, 7)])
        r1, r2, r3, r4, r5, r6 = c.parts
        ia = current_arrow(r1, 'I_a', LEFT, at=0.8)
        ib = current_arrow(r2, 'I_b', UP, at=0.82)
        others = VGroup(current_arrow(r3, 'I_c', UP, reverse=True, at=0.18),
                        current_arrow(r4, 'I_d', LEFT, at=0.86), current_arrow(r5, 'I_e', LEFT, at=0.86),
                        current_arrow(r6, 'I_f', UP, at=0.95))
        self.say('The node voltages also give us the current through any resistor.',
                 FadeIn(c), *[FadeIn(n) for n in c.nodes.values()], FadeIn(ia), FadeIn(ib), FadeIn(others),
                 run_time=2)
        rule = MathTex(r'I = {V_{\text{tail}} - V_{\text{tip}} \over R}', font_size=48).move_to([3.7, 2.1, 0])
        self.say("This is Ohm's law. Take the voltage at the tail of the arrow, subtract the voltage at the tip, "
                 'and divide by the resistance.', Write(rule), run_time=2)

        e = stack(node_eq('I_b', '=', r'{V_A - V_B \over R_2}', size=46),
                  node_eq('I_a', '=', r'{0 - V_A \over R_1}', '=', '-', r'{V_A \over R_1}', size=46),
                  node_eq('I_a', '=', r'{V_A - 0 \over R_1}', '=', r'{V_A \over R_1}', size=46),
                  top=0.3, x=2.4, gap=1.35)
        self.say('Look at I sub B. It flows from node A, to node B, through R two.',
                 ib.animate.set_color(COLORS['y']), Indicate(r2.body, color=COLORS['y']), Write(e[0][:2]),
                 run_time=2)
        self.say('So it is V sub A minus V sub B, over R two.', Write(e[0][2]))
        self.say('Now I sub A. It flows up, out of ground, and into node A. The tail is at zero volts.',
                 ib.animate.set_color(WHITE), ia.animate.set_color(COLORS['y']), Write(e[1][:2]), run_time=2)
        self.say('That makes it zero minus V sub A, over R one. There is a minus sign in the answer.',
                 Write(e[1][2:]), run_time=2)
        down = current_arrow(r1, 'I_a', LEFT, reverse=True, at=0.14, color=COLORS['y'])
        self.say('What if we draw the arrow the other way?', ReplacementTransform(ia, down))
        self.say('Now the tail is at node A, and the tip is at ground. The minus sign is gone.',
                 Write(e[2]), run_time=2)
        self.say('Both answers are right. The arrow only says which direction we are calling positive.')
        self.say('Try the other four in the quiz in the book.', down.animate.set_color(WHITE),
                 others.animate.set_color(COLORS['y']))
        self.finish()


STEPS = ('Label nodes and current directions', 'Use KCL on each non-reference node',
         "Use Ohm's law on the currents", 'Distribute and group like terms', 'Plug in values and solve')


class TheSteps(BookScene):
    def construct(self):
        self.title('The Steps for Nodal Analysis')

        table = VGroup(*[VGroup(*[Tex(t, font_size=40, color=color) for t in column])
                         for color, column in ((GRAY_B, ('Unknowns', 'Equations')),
                                               (WHITE, ('mesh currents', 'KVL on each mesh')),
                                               (COLORS['y'], ('node voltages', 'KCL on each node')))])
        for column, x in zip(table, (-4.3, -0.6, 3.9)):
            for cell, y in zip(column, (0.6, -0.5)):
                # Line up the capitals and short letters, so letters that hang down do not matter
                cell.move_to([x, y, 0]).shift(UP*(y - cell[0][0].get_bottom()[1]))
        heads = [Tex(text, font_size=44, color=color).move_to([x, 1.8, 0]) for text, color, x in
                 (('Mesh analysis', WHITE, -0.6), ('Nodal analysis', COLORS['y'], 3.9))]
        self.say('In mesh analysis, the unknowns are currents, and the equations come from K V L.',
                 FadeIn(heads[0]), FadeIn(table[0]), FadeIn(table[1]), run_time=2)
        self.say('Nodal analysis turns that around. The unknowns are voltages, and the equations come from K C L.',
                 FadeIn(heads[1]), FadeIn(table[2]), run_time=2)
        self.say('Nodes are easier to find than meshes, for people and for computers. '
                 'That is why most circuit simulators use nodal analysis.')
        self.clear_all()

        rows = VGroup(*[Tex(f'{i}. {s}', font_size=46) for i, s in enumerate(STEPS, 1)])
        for i, row in enumerate(rows):
            # Line up the numbers, so letters that hang down do not change the spacing
            row.shift(np.array([-4.2, 1.7 - 0.95*i, 0]) - row[0][0].get_corner(DL))
        lines = ('There are five steps. First, label the non-reference nodes, and pick a direction '
                 'for the current in each resistor.',
                 'Second, write K C L for each of those nodes.',
                 "Third, use Ohm's law to write the currents in terms of the node voltages.",
                 'Fourth, multiply out, and group the terms for each voltage.',
                 'Fifth, plug in the values, and solve the system.')
        for row, line in zip(rows, lines):
            self.say(line, FadeIn(row, shift=RIGHT*0.3))
        self.say('Only the first three are new. The last two are the same as in mesh analysis.',
                 rows[:3].animate.set_color(COLORS['y']))
        self.finish()


def flow(part, name, side, length=0.75, distance=0.42):
    """An arrow beside a resistor, from its first point to its second, and its current."""
    middle = part.middle + distance*side
    arrow = Arrow(middle - part.along*length/2, middle + part.along*length/2, buff=0, color=COLORS['y'],
                  stroke_width=4, tip_length=0.17)
    return VGroup(arrow, MathTex(name, font_size=28, color=COLORS['y']).next_to(arrow, side, buff=0.1))


def toy_circuit():
    x, x1, x2, y, top = -5.7, -3.1, -0.5, -2.0, 1.3
    cs = current_source([x, y], [x, top], 'I_S', '6' + A, side=LEFT, size=32, buff=0.12)
    r1 = resistor([x, top], [x1, top], 'R_1', '2' + OHM)
    r2 = resistor([x1, top], [x1, y], 'R_2', '4' + OHM, side=RIGHT, size=29)
    r3 = resistor([x1, top], [x2, top], 'R_3', '4' + OHM)
    r4 = resistor([x2, top], [x2, y], 'R_4', '2' + OHM, side=RIGHT, size=29)
    io = current_arrow(r2, 'I_O', LEFT, at=0.87)
    c = VGroup(cs, r1, r2, r3, r4, wire([x, y], [x2, y]), ground([x, y]), io)
    c.cs, c.r1, c.r2, c.r3, c.r4, c.io = cs, r1, r2, r3, r4, io
    c.nodes = {name: node([at, top], name, UP, color=NODES[name]) for at, name in zip((x, x1, x2), 'ABC')}
    return c


class ToyProblem(BookScene):
    def step(self, number):
        """Show the name of a step above the equations."""
        new = Tex(rf'Step {number}: {STEPS[number - 1]}', font_size=29, color=COLORS['y'])
        new.move_to([3.85, 2.8, 0])
        old, self.step_name = getattr(self, 'step_name', None), new
        return [FadeIn(new, shift=UP*0.2)] + ([FadeOut(old, shift=UP*0.2)] if old else [])

    def construct(self):
        self.title('Our First Toy Problem')

        c = toy_circuit()
        r1, r2, r3, r4, io = c.r1, c.r2, c.r3, c.r4, c.io
        self.say('We want I sub O, the current down through R two. We will use nodal analysis.',
                 FadeIn(c), run_time=2)

        a, b, d = c.nodes.values()
        self.say('Step one. There are three non-reference nodes: A, B, and C.', *self.step(1),
                 LaggedStart(*[FadeIn(n, scale=2) for n in (a, b, d)], lag_ratio=0.4), run_time=2)
        i1, i2, i3, i4 = (flow(r, f'I_{{R{i}}}', side) for i, r, side in
                          ((1, r1, DOWN), (2, r2, LEFT), (3, r3, DOWN), (4, r4, LEFT)))
        self.say('Then pick a direction for the current in each resistor. Any direction will do.',
                 LaggedStart(*[FadeIn(i) for i in (i1, i2, i3, i4)], lag_ratio=0.3), run_time=2)

        # Step 2
        tags = VGroup()
        k = stack(eq('I_S', '-', 'I_{R1}', '=', '0', size=40),
                  eq('I_{R1}', '-', 'I_{R2}', '-', 'I_{R3}', '=', '0', size=40),
                  eq('I_{R3}', '-', 'I_{R4}', '=', '0', size=40), top=2.0, x=5.3, gap=0.7)
        for name, row in zip('ABC', k):
            tags.add(Tex(f'{name}:', font_size=34, color=NODES[name]).move_to([0.75, row.get_y(), 0]))
        self.say('Step two: K C L. Currents that enter a node are positive, and currents that leave are negative.',
                 *self.step(2))
        self.say('At node A, the source flows in, and I R one flows out.',
                 Indicate(a, color=NODES['A'], scale_factor=1.5), FadeIn(tags[0]), Write(k[0]))
        self.say('At node B, I R one flows in, and the other two flow out.',
                 Indicate(b, color=NODES['B'], scale_factor=1.5), FadeIn(tags[1]), Write(k[1]))
        self.say('At node C, I R three flows in, and I R four flows out.',
                 Indicate(d, color=NODES['C'], scale_factor=1.5), FadeIn(tags[2]), Write(k[2]))

        # Step 3
        ab, b0 = r'{V_A - V_B \over R_1}', r'{V_B \over R_2}'
        bc, c0 = r'{V_B - V_C \over R_3}', r'{V_C \over R_4}'
        o = stack(node_eq('I_S', '-', ab, '=', '0'), node_eq(ab, '-', b0, '-', bc, '=', '0'),
                  node_eq(bc, '-', c0, '=', '0'), top=-0.5, x=5.9, gap=1.05)
        self.say("Step three: Ohm's law. Each current is the voltage at the tail of its arrow, "
                 'minus the voltage at the tip, over the resistance.', *self.step(3))
        self.say('I R one goes from A to B, so it is V sub A minus V sub B, over R one.',
                 Indicate(i1, color=COLORS['y'], scale_factor=1.3), Write(o[0]), run_time=2)
        self.say('The tip of I R two is at ground. That is zero volts, so we only need V sub B.',
                 Indicate(i2, color=COLORS['y'], scale_factor=1.3), Write(o[1]), run_time=2)
        self.say('R four is connected to ground in the same way.',
                 Indicate(i4, color=COLORS['y'], scale_factor=1.3), Write(o[2]), run_time=2)
        self.swap(k, o, tags)

        # Step 4
        f = lambda i: rf'{{1 \over R_{i}}}'
        g = stack(eq('-', f(1), 'b:V_A', '+', f(1), 'r:V_B', '=', '-I_S', size=27),
                  eq(f(1), 'b:V_A', '-', r'\left({1 \over R_1} + {1 \over R_2} + {1 \over R_3}\right)', 'r:V_B',
                     '+', f(3), 'g:V_C', '=', '0', size=27),
                  eq(f(3), 'r:V_B', '-', r'\left({1 \over R_3} + {1 \over R_4}\right)', 'g:V_C', '=', '0', size=27),
                  top=-1.3, x=6.3, gap=0.95)
        self.say('Step four: split up the fractions, and group the terms for each node voltage.',
                 *self.step(4), LaggedStart(*[Write(row) for row in g], lag_ratio=0.3), run_time=3)
        self.swap(o, g, tags)

        # Step 5
        h = lambda p, q: rf'\tfrac{{{p}}}{{{q}}}'
        n = stack(eq('-', h(1, 2), 'b:V_A', '+', h(1, 2), 'r:V_B', '=', '-6', size=40),
                  eq(h(1, 2), 'b:V_A', '-', 'r:V_B', '+', h(1, 4), 'g:V_C', '=', '0', size=40),
                  eq(h(1, 4), 'r:V_B', '-', h(3, 4), 'g:V_C', '=', '0', size=40), top=-1.3, x=5.3, gap=0.85)
        self.say('Step five: plug in the values. We have three equations, and three unknowns.',
                 *self.step(5), LaggedStart(*[Write(row) for row in n], lag_ratio=0.3), run_time=3)
        self.swap(g, n, tags)
        s = stack(eq('b:V_A', '=', 'b:26.4' + V, size=40), eq('r:V_B', '=', 'r:14.4' + V, size=40),
                  eq('g:V_C', '=', 'g:4.8' + V, size=40), top=-0.7, x=3.1, gap=0.65)
        self.say('Solve the system. V sub A is twenty-six point four volts, V sub B is fourteen point four, '
                 'and V sub C is four point eight.', LaggedStart(*[Write(row) for row in s], lag_ratio=0.4),
                 run_time=2.5)
        answer = node_eq('I_O', '=', r'{V_B \over R_2}', '=', r'{14.4' + V + r' \over 4' + OHM + '}', '=',
                         'y:3.6' + A, size=38)
        answer.shift(np.array([1.9, -3.0, 0]) - equals(answer).get_center())
        self.say('I sub O is the current through R two. So it is V sub B over R two: three point six amps.',
                 io.animate.set_color(COLORS['y']), Write(answer), run_time=2)
        self.say('Once we know the node voltages, we can find any other value in the circuit the same way.')
        self.finish()

    def swap(self, old, new, tags):
        """Move the new equations up into the place of the old ones."""
        up = UP*(1.95 - equals(new[0]).get_y())
        self.play(FadeOut(old, shift=UP*0.4), new.animate.shift(up),
                  *[tag.animate.set_y((equals(row).get_center() + up)[1]) for tag, row in zip(tags, new)],
                  run_time=0.8)


def coef(p, q):
    """A small fraction, for a coefficient."""
    return rf'\tfrac{{{p}}}{{{q}}}'


def tag_rows(names, rows, x=0.75):
    """A colored label in front of each equation: a node's letter, or other text in yellow."""
    return VGroup(*[Tex(f'{name}:', font_size=32, color=NODES.get(name, COLORS['y']))
                    .move_to([x, equals(row).get_y(), 0]) for name, row in zip(names, rows)])


def solved(values, top, x=3.4, gap=0.6, size=38):
    """The node voltages, one under the other."""
    rows = [node_eq(f'V_{name}', '=', value + V, size=size) for name, value in values]
    for (name, _), row in zip(values, rows):
        row[2].set_color(NODES[name])
    return stack(*rows, top=top, x=x, gap=gap)


def grounded_circuit():
    x, x1, x2, y, top = -5.8, -3.35, -0.9, -2.2, 1.5
    small = dict(size=29, buff=0.12)
    cs = current_source([x, y], [x, top], 'I_S', r'\tfrac{2}{3}' + A, side=LEFT, **small)
    r1 = resistor([x, top], [x1, top], 'R_1', '6' + OHM, size=32)
    r2 = resistor([x1, top], [x1, y], 'R_2', '12' + OHM, side=LEFT, **small)
    r3 = resistor([x1, top], [x2, top], 'R_3', '12' + OHM, size=32)
    vs = source([x2, y], [x2, top], 'V_S', '8' + V, side=RIGHT, **small)
    io = current_arrow(r2, 'I_O', LEFT, at=0.87, size=30)
    vo = VGroup(polarity(r3, DOWN, distance=0.38),
                MathTex('V_O', font_size=30).move_to(r3.middle + 0.38*DOWN))
    c = VGroup(cs, r1, r2, r3, vs, wire([x, y], [x2, y]), ground([x, y]), io, vo)
    c.cs, c.r1, c.r2, c.r3, c.vs, c.io, c.vo = cs, r1, r2, r3, vs, io, vo
    c.nodes = {name: node([at, top], name, UP, color=NODES[name]) for at, name in zip((x, x1, x2), 'ABC')}
    return c


class SourcesToGround(BookScene):
    def construct(self):
        self.title('Voltage Sources Connected to Ground')

        c = grounded_circuit()
        r1, r2, r3, vs, io, vo = c.r1, c.r2, c.r3, c.vs, c.io, c.vo
        self.say('This circuit has a voltage supply with one side connected to ground. We want V sub O and I sub O.',
                 FadeIn(c), run_time=2)

        nodes = list(c.nodes.values())
        flows = [flow(r1, 'I_{R1}', DOWN), flow(r2, 'I_{R2}', RIGHT), flow(r3, 'I_{R3}', DOWN, distance=0.8)]
        self.say('We start the same way, with the nodes and the currents. Three nodes means three equations.',
                 LaggedStart(*[FadeIn(m, scale=1.5) for m in nodes + flows], lag_ratio=0.2), run_time=2.5)
        self.say("But look at node C. It touches the voltage supply. K C L needs the current through the supply, "
                 "and Ohm's law can't give us that.", Indicate(nodes[2], color=NODES['C'], scale_factor=1.5),
                 Indicate(vs.body, color=COLORS['y'], scale_factor=1.3), run_time=2)

        ab = r'{V_A - V_B \over R_1}'
        e = stack(node_eq('V_C', '-', '0', '=', '8' + V, size=38), node_eq('I_S', '-', ab, '=', '0', size=33),
                  node_eq(ab, '-', r'{V_B \over R_2}', '-', r'{V_B - V_C \over R_3}', '=', '0', size=33),
                  top=1.5, x=5.7, gap=1.1)
        tags = tag_rows('CAB', e)
        kinds = VGroup(*[Tex(kind, font_size=32, color=color).next_to(tag, RIGHT, buff=0.2)
                         for kind, color, tag in zip(('KVL', 'KCL', 'KCL'), (COLORS['y'], WHITE, WHITE), tags)])
        self.say('So for each voltage supply, we write a K V L instead of a K C L.',
                 FadeIn(tags), FadeIn(kinds))
        self.say('Here is a quick way to do it. Take the node at the plus sign, subtract the node at the minus sign, '
                 'and set that equal to the supply.', Write(e[0]), run_time=2)
        short = node_eq('V_C', '=', '8' + V, size=38)
        short.shift(equals(e[0]).get_center() - equals(short).get_center())
        self.say('So V sub C is eight volts. We already have one of the answers.',
                 TransformMatchingTex(e[0], short))
        self.say("Nodes A and B get the usual K C L, and Ohm's law.", FadeOut(kinds[1:]), Write(e[1]), Write(e[2]),
                 run_time=2.5)

        n = stack(node_eq('V_C', '=', '8', size=38),
                  node_eq('-', coef(1, 6), 'V_A', '+', coef(1, 6), 'V_B', '=', '-', coef(2, 3), size=38),
                  node_eq(coef(1, 6), 'V_A', '-', coef(1, 3), 'V_B', '+', coef(1, 12), 'V_C', '=', '0', size=38),
                  top=2.0, x=5.4, gap=0.8)
        self.say('Group the terms, and plug in the values.', FadeOut(kinds[0]), FadeOut(short), FadeOut(e[1:]),
                 FadeIn(n), *[t.animate.set_y(equals(row).get_y()) for t, row in zip(tags, n)])
        s = solved((('A', '12'), ('B', '8'), ('C', '8')), top=-0.5)
        self.say('Solve the system. V sub A is twelve volts, and the other two are both eight.',
                 LaggedStart(*[Write(row) for row in s], lag_ratio=0.4), run_time=2)
        answers = stack(node_eq('V_O', '=', 'V_B', '-', 'V_C', '=', 'y:0' + V, size=38),
                        node_eq('I_O', '=', r'{V_B \over R_2}', '=', r'y:\tfrac{2}{3}' + A, size=38),
                        top=-2.45, x=2.0, gap=0.85)
        self.say('V sub O is V sub B minus V sub C. That is zero volts, so there is no current in R three.',
                 vo.animate.set_color(COLORS['y']), Write(answers[0]), run_time=2)
        self.say('I sub O is V sub B over R two. That is two thirds of an amp, which is everything the current '
                 'source supplies.', io.animate.set_color(COLORS['y']), Write(answers[1]), run_time=2)
        self.finish()


def super_node_circuit():
    xs, y, top = (-6.5, -4.45, -2.4, -0.35), -2.4, 0.9
    small = dict(size=28, buff=0.12)
    r1 = resistor([xs[0], top], [xs[0], y], 'R_1', '3' + OHM, side=RIGHT, **small)
    r2 = resistor([xs[0], top], [xs[1], top], 'R_2', '6' + OHM, **small)
    r3 = resistor([xs[1], top], [xs[1], y], 'R_3', '12' + OHM, side=LEFT, **small)
    vs = source([xs[2], top], [xs[1], top], 'V_S', '8' + V, side=UP, **small)
    r4 = resistor([xs[2], top], [xs[2], y], 'R_4', '4' + OHM, side=LEFT, **small)
    r5 = resistor([xs[2], top], [xs[3], top], 'R_5', '8' + OHM, **small)
    r6 = resistor([xs[3], top], [xs[3], y], 'R_6', '5' + OHM, side=LEFT, **small)
    io = current_arrow(vs, 'I_O', DOWN, reverse=True, at=0.83, size=28)
    c = VGroup(r1, r2, r3, vs, r4, r5, r6, wire([xs[0], y], [xs[3], y]), ground([xs[0], y]), io)
    region = Rectangle(width=2.75, height=1.95, color=ORANGE, stroke_width=4)
    region.move_to([(xs[1] + xs[2])/2, top + 0.28, 0])
    name = Tex('Super-node', font_size=32, color=ORANGE).next_to(region, UP, buff=0.12)
    c.r1, c.r2, c.r3, c.vs, c.r4, c.r5, c.r6, c.io = r1, r2, r3, vs, r4, r5, r6, io
    c.region = VGroup(region, name)
    c.nodes = {name: node([at, top], name, UP, color=NODES[name]) for at, name in zip(xs, 'ABCD')}
    return c


class SuperNode(BookScene):
    def construct(self):
        self.title('Voltage Sources Between Two Nodes')

        c = super_node_circuit()
        r2, r3, vs, r4, r5, io, nodes = c.r2, c.r3, c.vs, c.r4, c.r5, c.io, c.nodes
        self.say('This time the supply is between two nodes, and neither one is ground. '
                 'We want I sub O, the current through the supply.', FadeIn(c), run_time=2)
        self.say('There are four non-reference nodes: A, B, C, and D. So we need four equations.',
                 LaggedStart(*[FadeIn(n, scale=2) for n in nodes.values()], lag_ratio=0.3), run_time=2)

        kvl = node_eq('V_B', '-', 'V_C', '=', '8' + V, size=38)
        cut = node_eq('I_{R2}', '-', 'I_{R3}', '-', 'I_{R4}', '-', 'I_{R5}', '=', '0', size=38)
        ohm = node_eq(r'{V_A - V_B \over R_2}', '-', r'{V_B \over R_3}', '-', r'{V_C \over R_4}', '-',
                      r'{V_C - V_D \over R_5}', '=', '0', size=35)
        for row, at in ((kvl, [5.9, 2.2, 0]), (cut, [5.9, 1.2, 0]), (ohm, [6.35, 0.1, 0])):
            row.shift(np.array(at) - equals(row).get_center())
        self.say('The K V L works the same way. B is at the plus sign, and C is at the minus sign. '
                 'So V sub B minus V sub C is eight volts.', Indicate(vs.body, color=COLORS['y'], scale_factor=1.3),
                 Write(kvl), run_time=2)
        self.say('But K C L at node B is a problem, because we do not know the current through the supply. '
                 'Node C has the same problem.', *[Indicate(nodes[n], color=NODES[n], scale_factor=1.6) for n in 'BC'],
                 run_time=2)
        region, name = c.region
        self.say('So we draw a boundary around the supply and both of its nodes. This is called a super-node.',
                 Create(region), FadeIn(name), run_time=2)
        self.say('K C L works for a whole region too. What flows in has to flow out. '
                 'I sub O stays inside the boundary, so we do not need it.', Indicate(io, color=COLORS['y']),
                 Indicate(region, color=ORANGE, scale_factor=1.05), run_time=2)
        flows = [flow(r2, 'I_{R2}', DOWN), flow(r3, 'I_{R3}', RIGHT, distance=0.36),
                 flow(r4, 'I_{R4}', RIGHT, distance=0.36), flow(r5, 'I_{R5}', DOWN)]
        self.say('Four currents cross the boundary. I R two flows in, and the other three flow out.',
                 LaggedStart(*[FadeIn(f) for f in flows], lag_ratio=0.3), Write(cut), run_time=2.5)
        self.say("Now use Ohm's law, and watch which node each resistor touches. "
                 'R two and R three touch node B. R four and R five touch node C.', Write(ohm), run_time=2.5)

        n = stack(node_eq('V_B', '-', 'V_C', '=', '8', size=35),
                  node_eq(coef(1, 6), 'V_A', '-', coef(1, 4), 'V_B', '-', coef(3, 8), 'V_C', '+', coef(1, 8),
                          'V_D', '=', '0', size=35),
                  node_eq('-', coef(1, 2), 'V_A', '+', coef(1, 6), 'V_B', '=', '0', size=35),
                  node_eq(coef(1, 8), 'V_C', '-', coef(13, 40), 'V_D', '=', '0', size=35),
                  top=2.3, x=6.2, gap=0.72)
        tags = tag_rows(('KVL', 'BC', 'A', 'D'), n, x=0.9)
        tags[1].set_color(ORANGE)
        self.say('Nodes A and D get the usual K C L. With the values in, that makes four equations.',
                 FadeOut(cut), FadeOut(ohm), ReplacementTransform(kvl, n[0]), FadeIn(tags),
                 LaggedStart(*[FadeIn(row) for row in n[1:]], lag_ratio=0.3), run_time=2.5)
        s = solved((('A', '1.67'), ('B', '5.02'), ('C', '-2.98'), ('D', '-1.15')), top=-0.75, x=2.0, gap=0.55, size=35)
        # Two columns, to leave room for the answer
        s[2:].shift(RIGHT*2.9 + UP*1.1)
        self.say('Solve the system. V sub B is about five volts, and V sub C is about negative three. '
                 'They are eight volts apart, as they should be.',
                 LaggedStart(*[Write(row) for row in s], lag_ratio=0.3), run_time=2)
        answer = node_eq('I_O', '=', r'{V_C \over R_4}', '+', r'{V_C - V_D \over R_5}', '=',
                         r'y:-975~\text{mA}', size=35)
        answer.shift(np.array([1.5, -2.5, 0]) - equals(answer).get_center())
        self.say("Ohm's law does not work on a supply. So to find I sub O, use K C L at node C. "
                 'I sub O flows in, and the other two flow out.', Indicate(nodes['C'], color=NODES['C'],
                                                                         scale_factor=1.6),
                 Write(answer[:5]), run_time=2)
        self.say('It is about negative nine hundred seventy-five milliamps. The minus sign means that the current '
                 'really flows from C to B.', io.animate.set_color(COLORS['y']), Write(answer[5:]))
        self.finish()


def dependent_circuit():
    x, x1, x2, y, mid, top = -6.0, -3.6, -1.2, -2.6, 0.1, 2.1
    small = dict(size=28, buff=0.12)
    r1 = resistor([x, mid], [x, y], 'R_1', '8' + OHM, side=LEFT, **small)
    is1 = current_source([x, mid], [x1, mid], 'I_{S1}', '4' + A, side=UP, **small)
    r2 = resistor([x1, mid], [x1, y], 'R_2', '2' + OHM, side=LEFT, **small)
    is2 = current_source([x1, mid], [x2, mid], 'I_{S2}', '2I_O', side=UP, dependent=True, **small)
    r3 = resistor([x2, mid], [x2, y], 'R_3', '4' + OHM, side=LEFT, **small)
    r4 = resistor([x, top], [x2, top], 'R_4', '1' + OHM, **small)
    io = current_arrow(r1, 'I_O', LEFT, at=0.16, size=30)
    c = VGroup(r1, is1, r2, is2, r3, r4, wire([x, mid], [x, top]), wire([x2, top], [x2, mid]),
               wire([x, y], [x2, y]), ground([x, y]), io)
    c.r1, c.is1, c.r2, c.is2, c.r3, c.r4, c.io = r1, is1, r2, is2, r3, r4, io
    c.nodes = {'A': node([x, mid], 'A', LEFT, color=NODES['A']), 'B': node([x1, mid], 'B', UP, color=NODES['B']),
               'C': node([x2, mid], 'C', RIGHT, color=NODES['C'])}
    return c


class DependentSupplies(BookScene):
    def construct(self):
        self.title('Nodal Analysis with Dependent Supplies')

        c = dependent_circuit()
        r1, r2, is2, r3, r4, io = c.r1, c.r2, c.is2, c.r3, c.r4, c.io
        self.say('This circuit has a dependent supply. The diamond is a current supply, '
                 'and it gives two times I sub O.', FadeIn(c), run_time=2)
        self.say('I sub O is the current down through R one. So the supply depends on something that we do not know yet.',
                 Indicate(io, color=COLORS['y'], scale_factor=1.4), Indicate(r1.body, color=COLORS['y']), run_time=2)
        nodes = list(c.nodes.values())
        flows = [flow(r1, 'I_{R1}', RIGHT), flow(r2, 'I_{R2}', RIGHT), flow(r3, 'I_{R3}', RIGHT),
                 flow(r4, 'I_{R4}', DOWN)]
        self.say('There are no voltage supplies, so all three equations are K C L.',
                 LaggedStart(*[FadeIn(m, scale=1.5) for m in nodes + flows], lag_ratio=0.2), run_time=2.5)

        control = node_eq('I_O', '=', r'{V_A \over R_1}', size=38)
        control.shift(np.array([3.6, 2.3, 0]) - equals(control).get_center())
        frame = SurroundingRectangle(control, color=COLORS['y'], buff=0.15, stroke_width=2)
        self.say('First, write the control variable using the node voltages. I sub O flows from node A to ground, '
                 'so it is V sub A over R one.', Write(control), run_time=2)
        self.say('Always use the arrow that is drawn on the schematic for this, not one that you picked yourself.',
                 Create(frame), Indicate(io, color=COLORS['y'], scale_factor=1.4))

        ac = r'{V_A - V_C \over R_4}'
        k = stack(node_eq('-', r'{V_A \over R_1}', '-', 'I_{S1}', '-', ac, '=', '0', size=35),
                  node_eq('I_{S1}', '-', r'{V_B \over R_2}', '-', '2', 'y:I_O', '=', '0', size=35),
                  node_eq(ac, '+', '2', 'y:I_O', '-', r'{V_C \over R_3}', '=', '0', size=35),
                  top=0.9, x=5.8, gap=1.1)
        tags = tag_rows('ABC', k)
        self.say('Node A does not touch the diamond, so its K C L is nothing new.', FadeIn(tags[0]), Write(k[0]),
                 run_time=2)
        self.say('Node B does touch it. I S one flows in. I R two and the diamond flow out.',
                 Indicate(is2.body, color=COLORS['y'], scale_factor=1.3), FadeIn(tags[1]), Write(k[1]), run_time=2)
        self.say('Node C is similar, but here the diamond flows in.',
                 Indicate(is2.body, color=COLORS['y'], scale_factor=1.3), FadeIn(tags[2]), Write(k[2]), run_time=2)
        swapped = stack(k[0].copy(), node_eq('I_{S1}', '-', r'{V_B \over R_2}', '-', '2', r'{V_A \over R_1}', '=', '0',
                                             size=35),
                        node_eq(ac, '+', '2', r'{V_A \over R_1}', '-', r'{V_C \over R_3}', '=', '0', size=35),
                        top=0.9, x=5.8, gap=1.1)
        self.say('Now replace I sub O with V sub A over R one. The only unknowns left are the node voltages.',
                 *[ReplacementTransform(a, b) for a, b in zip(k[1], swapped[1])],
                 *[ReplacementTransform(a, b) for a, b in zip(k[2], swapped[2])], run_time=2)
        n = stack(node_eq('-', coef(9, 8), 'V_A', '+', 'V_C', '=', '4', size=38),
                  node_eq('-', coef(1, 4), 'V_A', '-', coef(1, 2), 'V_B', '=', '-4', size=38),
                  node_eq(coef(5, 4), 'V_A', '-', coef(5, 4), 'V_C', '=', '0', size=38), top=1.1, x=4.6, gap=0.75)
        self.say('Group the terms, and plug in the values.', FadeOut(k[0]), FadeOut(swapped[1:]), FadeIn(n),
                 *[t.animate.set_y(equals(row).get_y()) for t, row in zip(tags, n)])
        s = solved((('A', '-32'), ('B', '24'), ('C', '-32')), top=-1.1, x=3.0, gap=0.55)
        self.say('Solve the system. V sub A and V sub C are both negative thirty-two volts, '
                 'and V sub B is twenty-four.', LaggedStart(*[Write(row) for row in s], lag_ratio=0.4), run_time=2)
        answer = node_eq('I_O', '=', r'{V_A \over R_1}', '=', 'y:-4' + A, size=38)
        answer.shift(np.array([2.3, -3.1, 0]) - equals(answer).get_center())
        self.say('To find I sub O, use the control variable equation again. V sub A over R one is negative four amps.',
                 io.animate.set_color(COLORS['y']), TransformFromCopy(control, answer[:3]), FadeIn(answer[3:]),
                 run_time=2)
        self.finish()


class IdealOpAmp(BookScene):
    def construct(self):
        self.title('The Ideal Operational Amplifier')

        amp = opamp([-3.1, -0.4], height=2.8)
        leads = VGroup(wire(amp.minus, amp.minus + LEFT*1.8), wire(amp.plus, amp.plus + LEFT*1.8),
                       wire(amp.out, amp.out + RIGHT*1.1))
        volts = VGroup(MathTex('V_-', font_size=38).next_to(leads[0], LEFT, buff=0.15),
                       MathTex('V_+', font_size=38).next_to(leads[1], LEFT, buff=0.15))
        out = Tex('output', font_size=32, color=GRAY_A).next_to(leads[2], DOWN, buff=0.12).shift(RIGHT*0.2)
        self.say('An operational amplifier, or op-amp, has two inputs and one output.',
                 FadeIn(amp), FadeIn(leads), FadeIn(volts), FadeIn(out), run_time=2)
        names = VGroup(Tex('inverting', font_size=28, color=GRAY_A).next_to(leads[0], UP, buff=0.1),
                       Tex('non-inverting', font_size=28, color=GRAY_A).next_to(leads[1], DOWN, buff=0.1))
        self.say('The input with the minus sign is called the inverting input. '
                 'The one with the plus sign is the non-inverting input.',
                 LaggedStart(*[FadeIn(n) for n in names], lag_ratio=0.8), run_time=3)

        one = VGroup(Tex('1. The input voltages are equal', font_size=36), MathTex('V_+ = V_-', font_size=44))
        two = VGroup(Tex('2. No current in the inputs', font_size=36), MathTex('I_+ = I_- = 0', font_size=44))
        for rule, at in ((one, 2.0), (two, 0.3)):
            rule.arrange(DOWN, buff=0.25)
            rule.move_to([0, at, 0]).shift(RIGHT*(1.0 - rule[0].get_left()[0]))
            rule[1].set_color(COLORS['y'])
        self.say('For an ideal op-amp, we assume two things. First, the two input voltages are equal.',
                 Write(one), Indicate(volts, color=COLORS['y']), run_time=2)
        arrows = VGroup(*[Triangle(color=WHITE, fill_opacity=1, stroke_width=0).scale(0.13).rotate(-PI/2)
                          .move_to(p + LEFT*0.3) for p in (amp.minus, amp.plus)])
        zeros = VGroup(*[Tex('0 A', font_size=26, color=COLORS['y']).next_to(a, side, buff=0.08)
                         for a, side in zip(arrows, (DOWN, UP))])
        self.say('Second, no current flows into or out of the inputs.', Write(two), FadeIn(arrows), FadeIn(zeros),
                 run_time=2)

        # The path back from the output
        left, right, high = amp.minus + LEFT*0.75, amp.out + RIGHT*0.75, 2.2
        at = (left[0] + right[0])/2
        part = box([at - 1, high], [at + 1, high])
        path = VGroup(wire(right, [right[0], high], [at + 1, high]), part, wire([at - 1, high], [left[0], high], left))
        path.set_color(COLORS['y'])
        loop = Tex('negative feedback', font_size=30, color=COLORS['y']).next_to(part, UP, buff=0.15)
        warn = VGroup(*[Tex(t, font_size=34) for t in ('Assumption 1 needs', 'negative feedback')])
        warn[1].set_color(COLORS['y'])
        warn.arrange(RIGHT, buff=0.15).move_to([0, -1.3, 0]).shift(RIGHT*(1.0 - warn.get_left()[0]))
        warn[1].align_to(warn[0], UP)
        self.say('But be careful with the first one. It needs negative feedback: '
                 'a path from the output back to the inverting input.',
                 FadeOut(names[0]), LaggedStart(*[Create(p) for p in path], lag_ratio=0.7), FadeIn(loop), FadeIn(warn),
                 run_time=3)
        self.say('With that path, the op-amp adjusts its output until the two inputs match.',
                 Indicate(out, color=COLORS['y']), Indicate(volts, color=COLORS['y']), run_time=2)
        self.say('Without it, the inputs can be at different voltages. That also happens if the output is stuck '
                 'at its maximum or minimum.')
        uses = VGroup(Tex('Write a KVL for each op-amp', font_size=34),
                      Tex('No KCL at the output', font_size=34)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        uses.move_to([0, -2.5, 0]).shift(RIGHT*(1.0 - uses.get_left()[0]))
        self.say('In nodal analysis, the first assumption gives us a K V L. We write one for each op-amp.',
                 FadeIn(uses[0], shift=UP*0.2))
        self.say('But we do not write K C L at the output. There is a current there, and we do not know what it is.',
                 FadeIn(uses[1], shift=UP*0.2), Indicate(leads[2], color=COLORS['y']))
        self.finish()


def opamp_circuit():
    xa, xb, xc, y, high = -6.5, -4.2, -1.2, -2.6, 2.1
    amp = opamp([-2.75, 0], height=1.7)
    row, out = amp.minus[1], amp.out[1]
    small = dict(size=28, buff=0.12)
    K = r'~\text{k}\Omega'
    vs = source([xa, y], [xa, row], '', '10' + V, side=RIGHT, **small)
    r3k = resistor([xa, row], [xb, row], '', '3' + K, side=DOWN, **small)
    r15k = resistor([xb, high], [xc, high], '', '15' + K, **small)
    r5k = resistor([xc, out], [xc, y], '', '5' + K, side=RIGHT, **small)
    vo = VGroup(polarity(r5k, LEFT, distance=0.35), MathTex('V_O', font_size=30).move_to(r5k.middle + 0.42*LEFT))
    back = [wire([xc, out], [xc, high]), wire([xb, high], [xb, row])]
    plus = wire(amp.plus, [xb + 0.3, amp.plus[1]], [xb + 0.3, y])
    c = VGroup(vs, r3k, r15k, r5k, amp, *back, plus, wire([xb, row], amp.minus), wire(amp.out, [xc, out]),
               wire([xa, y], [xc, y]), ground([xa, y]), vo)
    c.vs, c.r3k, c.r15k, c.amp, c.back, c.plus, c.vo = vs, r3k, r15k, amp, back, plus, vo
    c.nodes = {'A': node([xa, row], 'A', UP, color=NODES['A']), 'B': node([xb, row], 'B', UL, color=NODES['B']),
               'C': node([xc, out], 'C', RIGHT, color=NODES['C'])}
    return c


class OpAmpExample(BookScene):
    def construct(self):
        self.title('Nodal Analysis with an Ideal Op-Amp')

        c = opamp_circuit()
        vs, r3k, r15k, amp, back, plus, vo = c.vs, c.r3k, c.r15k, c.amp, c.back, c.plus, c.vo
        self.say('Find V sub O. This circuit has one voltage supply, and one op-amp.', FadeIn(c), run_time=2)
        self.say('First, check for negative feedback. This path goes from the output to the inverting input, '
                 'so the two inputs are at the same voltage.',
                 Succession(*[Indicate(p, color=COLORS['y'], scale_factor=1) for p in
                              (back[0], r15k.body, back[1])]), run_time=3)
        nodes = list(c.nodes.values())
        self.say('There are three non-reference nodes, so we need three equations.',
                 LaggedStart(*[FadeIn(n, scale=2) for n in nodes], lag_ratio=0.4))

        e = stack(node_eq('V_A', '=', '10' + V, size=38), node_eq('V_B', '=', '0' + V, size=38),
                  node_eq(r'{V_A - V_B \over 3\text{k}}', '-', r'{V_B - V_C \over 15\text{k}}', '=', '0', size=38),
                  top=2.2, x=5.4, gap=0.95)
        tags = VGroup(*[Tex(t, font_size=30, color=GRAY_A) for t in ('KVL, supply', 'KVL, op-amp', 'KCL, B')])
        for tag, r in zip(tags, e):
            tag.move_to([0, equals(r).get_y(), 0]).shift(RIGHT*(0.35 - tag.get_left()[0]))
        self.say('The voltage supply gives us the first one. V sub A is ten volts.',
                 Indicate(vs.body, color=COLORS['y'], scale_factor=1.3), FadeIn(tags[0]), Write(e[0]))
        self.say('The op-amp gives us the second one. Its plus input is connected to ground, '
                 'so V sub B is zero volts.', Indicate(amp, color=COLORS['y'], scale_factor=1.1),
                 Indicate(plus, color=COLORS['y'], scale_factor=1), FadeIn(tags[1]), Write(e[1]), run_time=2)
        self.say('Node B is not wired to ground. The op-amp is what keeps it at zero volts.',
                 Indicate(nodes[1], color=NODES['B'], scale_factor=1.6))
        flows = [flow(r3k, 'I', UP)[0], flow(r15k, 'I', DOWN)[0]]
        self.say('The third one is K C L at node B. No current flows into the op-amp, '
                 'so there are only two resistors to think about.', *[FadeIn(f) for f in flows],
                 FadeIn(tags[2]), Write(e[2]), run_time=2.5)
        self.say('We do not write K C L at node C, because we do not know the current from the op-amp.',
                 Indicate(nodes[2], color=NODES['C'], scale_factor=1.6))
        put = node_eq(r'{10 \over 3\text{k}}', '+', r'{V_C \over 15\text{k}}', '=', '0', size=38)
        vc = node_eq('V_C', '=', '-50' + V, size=38)
        vc[2].set_color(NODES['C'])
        stack(put, vc, top=-0.95, x=5.4, gap=0.85)
        self.say('Put in the two values that we know, and solve for V sub C. It is negative fifty volts.',
                 Write(put), FadeIn(vc, shift=DOWN*0.2), run_time=2.5)
        answer = node_eq('V_O', '=', 'V_C', '-', '0', '=', 'y:-50' + V, size=38)
        answer.shift(np.array([3.3, -2.45, 0]) - equals(answer).get_center())
        self.say('V sub O is V sub C minus ground. So it is negative fifty volts too.',
                 vo.animate.set_color(COLORS['y']), Write(answer))
        gain = node_eq(r'\text{Gain}', '=', r'{V_O \over V_A}', '=', '-', r'{15\text{k} \over 3\text{k}}', '=', 'y:-5',
                       size=38)
        gain[2][3:].set_color(NODES['A'])
        gain.shift(np.array([2.4, -3.3, 0]) - equals(gain).get_center())
        self.say('The gain is the output divided by the input. Here it is the fifteen k resistor divided by '
                 'the three k resistor, times negative one. So the gain is negative five.',
                 Indicate(r15k.body, color=COLORS['y']), Indicate(r3k.body, color=COLORS['y']), Write(gain),
                 run_time=3)
        self.say('The minus sign means that the output has the opposite sign from the input. '
                 'That is why this circuit is called an inverting amplifier.',
                 Indicate(gain[4], color=COLORS['y'], scale_factor=1.6))
        self.finish()


def nodal_system(labels, rows, constants, unknowns='ABC', extra=(), at=(3.8, 1.1, 0), size=34, h_buff=0.95):
    """An empty matrix equation for node voltages, narrow enough to fit beside a circuit."""
    m = System(labels, rows, [f'V_{name}' for name in unknowns] + list(extra), constants, at=at, size=size,
               h_buff=h_buff)
    for name, entry in zip(unknowns, m.x.get_entries()):
        entry.set_color(NODES[name])
    # Center each row, since a fraction is taller than a whole number
    for unknown, row, constant, label in zip(m.x.get_entries(), m.entries, m.b.get_entries(), m.labels):
        for part in (*row, constant, label):
            part.set_y(unknown.get_y())
    if m.width > 6.1:
        m.scale(6.1/m.width)
    return m


class TheShortcut(BookScene):
    def construct(self):
        self.title('The Shortcut')

        c = toy_circuit()
        nodes = VGroup(*c.nodes.values())
        self.say('With practice, you can skip the algebra here too, and write the matrix straight from the circuit.',
                 FadeIn(c), FadeIn(nodes), run_time=2)
        half, quarter = coef(1, 2), coef(1, 4)
        m = nodal_system(['KCL A', 'KCL B', 'KCL C'],
                         [['-' + half, half, '0'], [half, '-1', quarter], ['0', quarter, '-' + coef(3, 4)]],
                         ['-6', '0', '0'])
        self.say('There are three nodes, and no voltage supplies. So we need three K C L rows, one for each node.',
                 *m.empty())

        def ask(text, old=None):
            new = Tex(text, font_size=30, color=COLORS['y']).move_to([3.85, 2.65, 0])
            return new, [FadeIn(new)] + ([FadeOut(old)] if old else [])

        q, show = ask(r'Resistors that touch A: add up $\tfrac{1}{R}$, negative')
        self.say('Start with node A. Which resistors touch it? Only R one. Enter one over R, and make it negative: '
                 'minus one half.', *show, *point_at(c.r1), m.enter(0, 0), run_time=2.5)
        q, show = ask(r'Resistors between A and B: $\tfrac{1}{R}$, positive', q)
        self.say('Which resistors are between A and B? R one again. This time it is positive: one half.',
                 *show, *point_at(c.r1), m.enter(0, 1), run_time=2.5)
        self.say('No resistor goes straight from A to C, so enter zero.', m.enter(0, 2))
        q, show = ask('Current sources into A, negative', q)
        self.say('Then the sources. Six amps flow into node A. That moves to the other side of the equation, '
                 'so enter minus six.', *show, *point_at(c.cs), m.right(0), run_time=2.5)
        q, show = ask('The same questions for B', q)
        self.say('Now node B. R one, R two and R three all touch it. One half, plus one quarter, plus one quarter '
                 'is one. So enter minus one.', *show, *point_at(c.r1, c.r2, c.r3), m.enter(1, 1), run_time=2.5)
        self.say('R one goes to A, so enter one half. R three goes to C, so enter one quarter.',
                 *point_at(c.r1, c.r3), m.enter(1, 0), m.enter(1, 2), run_time=2.5)
        self.say('R two goes to ground. That is zero volts, so it has no column. '
                 'And no source touches B, so enter zero.', *point_at(c.r2), m.right(1), run_time=2)
        q, show = ask('The same questions for C', q)
        self.say('Last, node C. R three and R four touch it. One quarter plus one half is three quarters, '
                 'and it is negative.', *show, *point_at(c.r3, c.r4), m.enter(2, 2), run_time=2.5)
        self.say('R three goes to B, so enter one quarter. The other two are zero.',
                 *point_at(c.r3), m.enter(2, 1), m.enter(2, 0), m.right(2), run_time=2)
        s = solved((('A', '26.4'), ('B', '14.4'), ('C', '4.8')), top=-1.1, x=3.4)
        self.say('Solve it, and the node voltages are the same as before.', FadeOut(q),
                 *[Write(row) for row in s])
        self.say('There is a pattern to help you check. The numbers on the diagonal are negative.',
                 *[Indicate(m.entries[i][i], color=COLORS['y'], scale_factor=1.4) for i in range(3)])
        self.say('The others are positive or zero, and they match across the diagonal, because a resistor '
                 'between two nodes touches both of them.',
                 *[Indicate(m.entries[i][j], color=COLORS['y'], scale_factor=1.4)
                   for i in range(3) for j in range(3) if i != j], run_time=2)
        self.finish()


class ShortcutVoltageSources(BookScene):
    def construct(self):
        self.title('The Shortcut with Voltage Sources')

        c = grounded_circuit()
        sixth = coef(1, 6)
        m = nodal_system(['KCL A', 'KCL B', 'KVL $V_S$'],
                         [['-' + sixth, sixth, '0'], [sixth, '-' + coef(1, 3), coef(1, 12)], ['0', '0', '1']],
                         ['-' + coef(2, 3), '0', '8'])
        self.say('The shortcut works with voltage supplies too. Each supply gets a K V L row.',
                 FadeIn(c), FadeIn(VGroup(*c.nodes.values())), *m.empty(), run_time=2)
        self.say('The rows for nodes A and B are filled in just as before.',
                 LaggedStart(*m.row(0), *m.row(1), lag_ratio=0.4), run_time=3)
        self.say('For the K V L row, which node is at the plus sign of the supply? Node C, so enter one.',
                 *point_at(c.vs), Indicate(c.nodes['C'], color=NODES['C'], scale_factor=1.5), m.enter(2, 2),
                 run_time=2)
        self.say('The minus sign is at ground, which has no column. So the other two are zero.',
                 m.enter(2, 0), m.enter(2, 1))
        self.say('On the right, enter the voltage of the supply: eight volts.', *point_at(c.vs), m.right(2))
        s = solved((('A', '12'), ('B', '8'), ('C', '8')), top=-1.1, x=3.4)
        self.say('The answers are twelve, eight, and eight volts, as before.', *[Write(row) for row in s])
        self.clear_all()

        c = super_node_circuit()
        eighth = coef(1, 8)
        m = nodal_system(['KVL $V_S$', 'KCL BC', 'KCL A', 'KCL D'],
                         [['0', '1', '-1', '0'], [sixth, '-' + coef(1, 4), '-' + coef(3, 8), eighth],
                          ['-' + coef(1, 2), sixth, '0', '0'], ['0', '0', eighth, '-' + coef(13, 40)]],
                         ['8', '0', '0', '0'], unknowns='ABCD')
        m.labels[1].set_color(ORANGE)
        self.say('If the supply is between two nodes, there is a K V L row for the supply, '
                 'and a K C L row for the super-node.', FadeIn(c), FadeIn(VGroup(*c.nodes.values())),
                 FadeIn(c.region), *m.empty(), run_time=2)
        self.say('K V L first. B is at the plus sign, so enter one. C is at the minus sign, so enter minus one. '
                 'The supply is eight volts.', *point_at(c.vs), LaggedStart(*m.row(0), lag_ratio=0.4), run_time=3)
        self.say('For the super-node, look at the resistors that cross the boundary.',
                 Indicate(c.region[0], color=ORANGE, scale_factor=1.05), *point_at(c.r2, c.r3, c.r4, c.r5),
                 run_time=2)
        self.say('R two and R three touch B. One sixth plus one twelfth is one quarter, so enter minus one quarter.',
                 *point_at(c.r2, c.r3), m.enter(1, 1), run_time=2.5)
        self.say('R four and R five touch C. One quarter plus one eighth is three eighths, and it is negative too.',
                 *point_at(c.r4, c.r5), m.enter(1, 2), run_time=2.5)
        self.say('At the other end, R two goes to A, and R five goes to D. Those are positive: '
                 'one sixth, and one eighth.', *point_at(c.r2, c.r5), m.enter(1, 0), m.enter(1, 3), m.right(1),
                 run_time=2.5)
        self.say('Nodes A and D are filled in as usual.',
                 LaggedStart(*m.row(2), *m.row(3), lag_ratio=0.3), run_time=2.5)
        s = solved((('A', '1.67'), ('B', '5.02'), ('C', '-2.98'), ('D', '-1.15')), top=-1.4, x=2.0, size=35)
        s[2:].shift(RIGHT*2.9 + UP*1.2)
        self.say('Solve it, and the answers are the same again.', *[Write(row) for row in s])
        self.finish()


class AdvancedShortcut(BookScene):
    def construct(self):
        self.title('The Advanced Shortcut')

        c = dependent_circuit()
        self.say('With a dependent supply, slow down. It is easy to put a number in the wrong place.',
                 FadeIn(c), FadeIn(VGroup(*c.nodes.values())), run_time=2)
        m = nodal_system(['KCL A', 'KCL B', 'KCL C', '$I_O$'],
                         [['-' + coef(9, 8), '0', '1', '0'], ['0', '-' + coef(1, 2), '0', '-2'],
                          ['1', '0', '-' + coef(5, 4), '2'], [coef(1, 8), '0', '0', '-1']],
                         ['4', '-4', '0', '0'], extra=['y:I_O'], at=(3.8, 1.3, 0))
        self.say('One way to do it is to make I sub O a fourth unknown, with a row of its own.', *m.empty(),
                 Indicate(c.io, color=COLORS['y'], scale_factor=1.4))
        self.say('For the node voltages, fill in the K C L rows as usual.',
                 LaggedStart(*[m.enter(i, j) for i in range(3) for j in range(3)], lag_ratio=0.3), run_time=3)
        self.say('The right side is the usual kind too. I S one flows out of A, so enter four. '
                 'It flows into B, so enter minus four.', *point_at(c.is1),
                 LaggedStart(*[m.right(i) for i in range(3)], lag_ratio=0.5), run_time=3)
        self.say('Now the diamond. It takes two I sub O out of node B, so enter minus two. '
                 'It brings two I sub O into node C, so enter two.', *point_at(c.is2),
                 LaggedStart(*[m.enter(i, 3) for i in range(3)], lag_ratio=0.5), run_time=3)
        rule = node_eq('y:I_O', '=', coef(1, 8), 'V_A', r'\quad\Rightarrow\quad', coef(1, 8), 'V_A', '-', 'y:I_O', '=',
                       '0', size=36).move_to([3.85, -0.75, 0])
        self.say('The last row says that I sub O is V sub A over eight. So: one eighth, zero, zero, and minus one.',
                 *point_at(c.r1), Write(rule), LaggedStart(*m.row(3), lag_ratio=0.4), run_time=3)
        s = solved((('A', '-32'), ('B', '24'), ('C', '-32')), top=-1.6, x=2.1, size=36)
        io = eq('y:I_O', '=', 'y:-4' + A, size=36)
        io.shift(np.array([5.3, s[1].get_y(), 0]) - equals(io).get_center())
        self.say('Solving the system gives the node voltages and I sub O at once.',
                 *[Write(row) for row in s], Write(io))
        hybrid = Tex('Hybrid: shortcut for A; by hand for B and C', font_size=29, color=COLORS['y'])
        hybrid.move_to([3.8, -3.5, 0])
        self.say('Or use the hybrid from mesh analysis. Take the shortcut for node A, '
                 'and write out the nodes that touch the diamond by hand.', FadeIn(hybrid),
                 Indicate(c.nodes['B'], color=NODES['B'], scale_factor=1.5),
                 Indicate(c.nodes['C'], color=NODES['C'], scale_factor=1.5))
        self.clear_all()

        c = opamp_circuit()
        over = lambda p, q: rf'\tfrac{{{p}}}{{{q}\text{{k}}}}'
        m = nodal_system(['KVL supply', 'KVL op-amp', 'KCL B'],
                         [['1', '0', '0'], ['0', '1', '0'], [over(1, 3), '-' + over(6, 15), over(1, 15)]],
                         ['10', '0', '0'])
        self.say('An op-amp adds a K V L row too. This circuit has two of those, and one K C L row.',
                 FadeIn(c), FadeIn(VGroup(*c.nodes.values())), *m.empty(), run_time=2)
        self.say('The supply row says that V sub A is ten volts: one, zero, zero, and ten.',
                 *point_at(c.vs), LaggedStart(*m.row(0), lag_ratio=0.4), run_time=2.5)
        self.say('The op-amp keeps its inputs equal, and the plus input is at ground. So V sub B is zero volts: '
                 'zero, one, zero, and zero.', Indicate(c.amp, color=COLORS['y'], scale_factor=1.1),
                 LaggedStart(*m.row(1), lag_ratio=0.4), run_time=2.5)
        self.say('At node B, no current flows into the op-amp. So only count the two resistors: '
                 'one over three k, plus one over fifteen k, is six over fifteen k. It is negative.',
                 *point_at(c.r3k, c.r15k), m.enter(2, 1), run_time=2.5)
        self.say('The three k goes to A, and the fifteen k goes to C. Those are positive.',
                 *point_at(c.r3k, c.r15k), m.enter(2, 0), m.enter(2, 2), m.right(2), run_time=2.5)
        self.say('There is no K C L row for node C, because it is the output of the op-amp.',
                 Indicate(c.nodes['C'], color=NODES['C'], scale_factor=1.6))
        s = solved((('A', '10'), ('B', '0'), ('C', '-50')), top=-1.1, x=3.4)
        self.say('The answers are ten, zero, and negative fifty volts, just as before.', *[Write(row) for row in s])
        self.finish()


class Strategy(BookScene):
    PLAN = ((0, '1. How many non-reference nodes?'),
            (0, '2. Any voltage supplies?'),
            (1, "To ground: KVL instead of that node's KCL"),
            (1, 'Between two nodes: KVL, and KCL for the super-node'),
            (0, '3. Any op-amps?'),
            (1, 'KVL for the inputs, and no KCL at the output'),
            (0, '4. Any dependent supplies?'),
            (0, '5. Write the equations'),
            (0, '6. Solve the system'),
            (0, '7. Find what you were asked for'),
            (1, 'A voltage: subtract the node voltages'),
            (1, "A resistor's current: Ohm's law"),
            (1, 'The current in a voltage supply or an op-amp output: KCL'))

    def construct(self):
        self.title('Strategy for Nodal Analysis')

        lines = VGroup()
        for i, (level, text) in enumerate(self.PLAN):
            line = Tex(text, font_size=30 if level else 37)
            start = np.array([-4.6 + 0.8*level, 2.55 - 0.475*i, 0])
            # Line up the capitals and numbers, so letters that hang down do not matter
            line.shift(start - line[0][0].get_corner(DL))
            lines.add(line)
        self.last = None

        def show(i):
            old, self.last = self.last, lines[i]
            return [FadeIn(lines[i].set_color(COLORS['y']), shift=RIGHT*0.3)] + (
                [old.animate.set_color(WHITE)] if old else [])

        self.say('Before you write anything, look at the circuit and make a plan.')
        self.say('First, count the non-reference nodes. That is how many unknowns you have, '
                 'and how many equations you need.', *show(0))
        self.say('Second, look for voltage supplies. Each one gives you a K V L equation.', *show(1))
        self.say('If one side is connected to ground, skip the K C L for the node on the other side.', *show(2))
        self.say('If it is between two nodes, write the K C L for both of them together: a super-node.', *show(3))
        self.say('Third, look for op-amps.', *show(4))
        self.say('With negative feedback, the inputs are equal, and that gives you a K V L. '
                 'Do not write K C L at the output.', *show(5))
        self.say('Fourth, look for dependent supplies. Write what controls them using the node voltages.', *show(6))
        self.say('Fifth, write the equations. Be careful with the signs, and the order of the terms.', *show(7))
        self.say('Sixth, solve the system, any way you like.', *show(8))
        self.say('Last, use the node voltages to find what you were asked for.', *show(9))
        self.say('For a voltage, take the node at the plus sign, minus the node at the minus sign.', *show(10))
        self.say("For the current in a resistor, use Ohm's law.", *show(11))
        self.say("For the current in a voltage supply, or from an op-amp, Ohm's law does not work. "
                 'Use K C L at a node next to it.', *show(12))
        self.say('It is the same plan every time. That is what makes nodal analysis a method.',
                 lines[12].animate.set_color(WHITE))
        self.finish()
