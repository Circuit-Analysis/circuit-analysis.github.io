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
NODES = {'A': COLORS['b'], 'B': COLORS['r'], 'C': COLORS['g']}


def node_eq(*tokens, size=36):
    """An equation like eq(), with node voltages colored inside fractions too.

    A fraction is one token, such as r'{V_A - V_B \\over R_1}'.
    """
    equation = eq(*tokens, size=size)
    for part, token in zip(equation, tokens):
        if r'\over' in token:
            glyph = 0
            for term in re.findall(r'V_[ABC]|0|-', token.split(r'\over')[0]):
                if term[0] == 'V':
                    part[glyph:glyph + 2].set_color(NODES[term[2]])
                glyph += 2 if term[0] == 'V' else 1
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


class ToyProblem(BookScene):
    def step(self, number):
        """Show the name of a step above the equations."""
        new = Tex(rf'Step {number}: {STEPS[number - 1]}', font_size=29, color=COLORS['y'])
        new.move_to([3.85, 2.8, 0])
        old, self.step_name = getattr(self, 'step_name', None), new
        return [FadeIn(new, shift=UP*0.2)] + ([FadeOut(old, shift=UP*0.2)] if old else [])

    def construct(self):
        self.title('Our First Toy Problem')

        x, x1, x2, y, top = -5.7, -3.1, -0.5, -2.0, 1.3
        cs = current_source([x, y], [x, top], 'I_S', '6' + A, side=LEFT, size=32, buff=0.12)
        r1 = resistor([x, top], [x1, top], 'R_1', '2' + OHM)
        r2 = resistor([x1, top], [x1, y], 'R_2', '4' + OHM, side=RIGHT, size=29)
        r3 = resistor([x1, top], [x2, top], 'R_3', '4' + OHM)
        r4 = resistor([x2, top], [x2, y], 'R_4', '2' + OHM, side=RIGHT, size=29)
        io = current_arrow(r2, 'I_O', LEFT, at=0.87)
        c = VGroup(cs, r1, r2, r3, r4, wire([x, y], [x2, y]), ground([x, y]), io)
        self.say('We want I sub O, the current down through R two. We will use nodal analysis.',
                 FadeIn(c), run_time=2)

        a, b, d = (node([at, top], name, UP, color=NODES[name]) for at, name in ((x, 'A'), (x1, 'B'), (x2, 'C')))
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
