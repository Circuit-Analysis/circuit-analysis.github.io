"""Animations for chapter 7, Mesh Analysis.

One scene for each section. See ../book_scene.py for how to render them.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from book_scene import *  # noqa: E402
from circuit import *  # noqa: E402

V, OHM, A = r'~\text{V}', r'~\Omega', r'~\text{A}'


class MeshCurrents(BookScene):
    def construct(self):
        self.title('Relating Circuit Values to Mesh Currents')

        # Left, middle and right of the circuit; bottom, middle and top
        x0, x1, x2 = -6.2, -3.3, -0.4
        y0, y1, y2 = -2.5, 0.2, 2.5
        ra = box([x0, y0], [x0, y1])
        rb = box([x0, y1], [x1, y1])
        rc = box([x1, y1], [x2, y1])
        rd = box([x2, y1], [x2, y0])
        re = box([x1, y1], [x1, y0])
        top = (x0 + x2)/2
        rf = box([top - 1, y2], [top + 1, y2])
        wires = VGroup(wire([x0, y1], [x0, y2], [top - 1, y2]), wire([top + 1, y2], [x2, y2], [x2, y1]),
                       wire([x0, y0], [x2, y0]))
        circuit = VGroup(ra, rb, rc, rd, re, rf, wires)
        ia = current_arrow(ra, 'I_a', LEFT)
        ib = current_arrow(rb, 'I_b', UP)
        ic = current_arrow(rc, 'I_c', UP, reverse=True)
        i1 = mesh_current([(x0 + x1)/2, (y0 + y1)/2], 'I_1', COLORS['b'], radius=0.7)
        i2 = mesh_current([(x1 + x2)/2, (y0 + y1)/2], 'I_2', COLORS['r'], radius=0.7)
        i3 = mesh_current([top, 1.45], 'I_3', COLORS['g'], radius=0.45)

        self.say('This circuit has three meshes.', FadeIn(circuit))
        self.say('Give each one its own current. Here they all flow clockwise.',
                 LaggedStart(*[Create(m.arc) for m in (i1, i2, i3)], lag_ratio=0.4),
                 LaggedStart(*[FadeIn(m.label) for m in (i1, i2, i3)], lag_ratio=0.4), run_time=3)
        self.say('For now, let us pretend that we already know these mesh currents.')
        self.say('Then we can use them to find any other current in the circuit.',
                 LaggedStart(*[FadeIn(i, scale=1.5) for i in (ia, ib, ic)], lag_ratio=0.3))

        questions = VGroup(Tex('1. Does the mesh current touch the arrow?', font_size=34),
                           Tex('2. Does it go the same way?', font_size=34))
        questions.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.6, 2.1, 0]).to_edge(RIGHT, buff=0.35)
        self.say('For each mesh current, ask two questions. Does it touch the arrow?',
                 FadeIn(questions[0], shift=UP*0.2))
        self.say('And if it does, does it go the same way?', FadeIn(questions[1], shift=UP*0.2))

        a_line = eq('I_a', '=', 'b:I_1', size=52)
        b_line = eq('I_b', '=', 'b:I_1', 'g:-', 'g:I_3', size=52)
        c_line = eq('I_c', '=', 'g:I_3', 'r:-', 'r:I_2', size=52)
        stack(a_line, b_line, c_line, top=0.4, x=2.9, gap=1.1)

        self.say('Start with I sub A.', ia.animate.set_color(COLORS['y']), Write(a_line[:2]))
        self.say('Only I one touches it, and it goes the same way.',
                 Indicate(i1, color=COLORS['b'], scale_factor=1.25))
        # A small "a" is read as the word, and gets lost. A capital and a pause keep it clear.
        self.say('So I sub A <break time="0.3s" /> equals I one.', TransformFromCopy(i1.label, a_line[2]))
        self.say('Now I sub B.', ia.animate.set_color(WHITE), ib.animate.set_color(COLORS['y']),
                 Write(b_line[:2]))
        self.say('I one touches it, and goes the same way: plus I one.',
                 Indicate(i1, color=COLORS['b'], scale_factor=1.25), TransformFromCopy(i1.label, b_line[2]))
        self.say('I two does not touch it, so we leave it out.',
                 i2.animate(rate_func=there_and_back).set_opacity(0.2))
        self.say('I three touches it, but goes the opposite way: minus I three.',
                 Indicate(i3, color=COLORS['g'], scale_factor=1.25), FadeIn(b_line[3]),
                 TransformFromCopy(i3.label, b_line[4]))
        corner = node([x0, y1], color=COLORS['y'])
        self.say('Writing K C L at this point gives the same answer.', FadeIn(corner, scale=3))
        self.say('Now try I sub C. Pause here if you need some time.', FadeOut(corner),
                 ib.animate.set_color(WHITE), ic.animate.set_color(COLORS['y']), Write(c_line[:2]))
        self.say('I three goes the same way, and I two goes the opposite way.',
                 Indicate(i3, color=COLORS['g'], scale_factor=1.25),
                 Indicate(i2, color=COLORS['r'], scale_factor=1.25),
                 TransformFromCopy(i3.label, c_line[2]), FadeIn(c_line[3]),
                 TransformFromCopy(i2.label, c_line[4]))
        self.say('Once we know the mesh currents, every other current follows.',
                 ic.animate.set_color(WHITE))
        self.finish()


def toy_circuit(x=-6, y=-2, width=2.9, height=3.3):
    """The 21 V circuit that runs through the first half of the chapter."""
    x1, x2, top = x + width, x + 2*width, y + height
    c = VGroup()
    c.vs = source([x, y], [x, top], 'V_S', '21' + V, side=LEFT, size=32, buff=0.12)
    c.r1 = resistor([x, top], [x1, top], 'R_1', '6' + OHM)
    c.r2 = resistor([x1, top], [x1, y], 'R_2', '24' + OHM, side=RIGHT, size=29, buff=0.28)
    c.r3 = resistor([x1, top], [x2, top], 'R_3', '14' + OHM)
    c.r4 = resistor([x2, top], [x2, y], 'R_4', '10' + OHM, side=RIGHT, size=29)
    c.bottom = wire([x, y], [x2, y])
    c.ground = ground([x1, y])
    c.node = node([x1, top], 'A')
    c.corners = (x, x1, x2, y, top)
    c.add(c.vs, c.r1, c.r2, c.r3, c.r4, c.bottom, c.ground, c.node)
    return c


class ToyProblem(BookScene):
    def construct(self):
        self.title('Our First Toy Problem')

        c = toy_circuit(x=-5.4)
        x, x1, x2, y, top = c.corners
        self.say('Find the voltage at node A. First, we will use the tools we already have.',
                 FadeIn(c), run_time=2)
        self.play(Indicate(c.node, color=COLORS['y'], scale_factor=1.5))

        note = lambda *t: eq(*t, size=40)
        n1 = note('R_3', '+', 'R_4', '=', '14' + OHM, '+', '10' + OHM, '=', 'y:24' + OHM)
        n2 = note(r'24\,\|\,24', '=', 'y:12' + OHM)
        n3 = note('V_A', '=', '21' + V, r'\times', r'{12 \over 12 + 6}')
        n4 = note('V_A', '=', 'r:14' + V)
        stack(n1, n2, n3, n4, top=1.5, x=2.4, gap=1.1)

        plain = wire([x1, top], [x2, top])
        r34 = resistor([x2, top], [x2, y], 'R_3 + R_4', '24' + OHM, side=RIGHT, size=30)
        self.say('R three and R four are in series. Together they make twenty-four ohms.',
                 ReplacementTransform(VGroup(c.r3, c.r4), VGroup(plain, r34)), Write(n1), run_time=2)
        r12 = resistor([x1, top], [x1, y], r'R_2 \,\|\, (R_3 + R_4)', '12' + OHM, side=RIGHT,
                       size=30)
        short = wire([x, y], [x1, y])
        self.say('That is in parallel with R two, which is also twenty-four ohms. Half of that is twelve.',
                 ReplacementTransform(VGroup(c.r2, plain, r34), r12),
                 ReplacementTransform(c.bottom, short), Write(n2), run_time=2)
        self.say('What is left is a voltage divider.',
                 Indicate(c.r1.body, color=COLORS['y']), Indicate(r12.body, color=COLORS['y']))
        self.say('V sub A is twenty-one volts, times twelve over eighteen.', Write(n3))
        self.say('That is fourteen volts.', Write(n4))
        box_ = SurroundingRectangle(n4, color=COLORS['y'], buff=0.2)
        self.say('Remember that answer. Mesh analysis should give us the same one.', Create(box_))
        self.say('This way needed a good idea at every step. Mesh analysis uses the same steps every time.')
        self.finish()


STEPS = ('Assign mesh currents', 'Use KVL on each mesh', "Use Ohm's law on each resistor",
         'Distribute and group like terms', 'Plug in values and solve')


class TheSteps(BookScene):
    def step(self, number):
        """Show the name of a step above the equations."""
        new = Tex(rf'Step {number}: {STEPS[number - 1]}', font_size=36, color=COLORS['y'])
        new.move_to([3.7, 2.4, 0])
        old, self.step_name = getattr(self, 'step_name', None), new
        return [FadeIn(new, shift=UP*0.2)] + ([FadeOut(old, shift=UP*0.2)] if old else [])

    def pair(self, first, second, y=1.3, x=6.2, size=34):
        """The equation for each mesh, one above the other."""
        return stack(eq(*first, size=size), eq(*second, size=size), top=y, x=x, gap=0.85)

    def move_up(self, old, new):
        """Put the new pair of equations in place of the old one."""
        self.play(FadeOut(old, shift=UP*0.4), new.animate.shift(UP*2.1), run_time=0.8)

    def construct(self):
        self.title('The Steps for Mesh Analysis')

        rows = VGroup(*[Tex(f'{i}. {s}', font_size=46) for i, s in enumerate(STEPS, 1)])
        for i, row in enumerate(rows):
            # Line up the numbers, so letters that hang down do not change the spacing
            row.shift(np.array([-3.6, 1.7 - 0.95*i, 0]) - row[0][0].get_corner(DL))
        self.say('Mesh analysis has five steps.',
                 LaggedStart(*[FadeIn(r, shift=RIGHT*0.3) for r in rows], lag_ratio=0.5), run_time=1.5)
        self.say('Let us use them on the same circuit, and look for the voltage at node A.')
        self.play(FadeOut(rows), run_time=0.6)

        c = toy_circuit(x=-5.6, y=-2, width=2.6)
        x, x1, x2, y, top = c.corners
        mid = (y + top)/2
        i1 = mesh_current([(x + x1)/2, mid], 'I_1', COLORS['r'], radius=0.45)
        i2 = mesh_current([x2 - 0.98, mid], 'I_2', COLORS['b'], radius=0.34, size=32)
        self.play(FadeIn(c), run_time=1)
        self.say('Step one: give each mesh a current. We will make them both clockwise.',
                 *self.step(1), Create(i1.arc), FadeIn(i1.label), Create(i2.arc), FadeIn(i2.label),
                 run_time=2)
        self.say('The direction is up to you. If you guess wrong, the answer comes out negative.')

        # Step 2: signs for mesh 1 in red, and for mesh 2 in blue
        red = VGroup(polarity(c.r1, DOWN, COLORS['r']), polarity(c.r2, LEFT, COLORS['r']))
        blue = VGroup(polarity(c.r3, DOWN, COLORS['b']), polarity(c.r4, LEFT, COLORS['b']),
                      polarity(c.r2, RIGHT, COLORS['b'], flip=True))
        self.say('Step two: use K V L on each mesh. First, mark the polarity of each resistor.',
                 *self.step(2), LaggedStart(FadeIn(red), FadeIn(blue), lag_ratio=0.6), run_time=2.5)
        self.say('Look at R two. The two currents cross it in opposite directions, '
                 'so its signs depend on the mesh.',
                 Circumscribe(VGroup(c.r2.body, red[1], blue[2]), color=COLORS['y']), run_time=2)
        k = self.pair(('V_S', '-', 'V_{R1}', '-', 'V_{R2}', '=', '0'),
                      ('-', 'V_{R2}', '-', 'V_{R3}', '-', 'V_{R4}', '=', '0'))
        names = VGroup(*[Tex(f'Mesh {i}:', font_size=28, color=COLORS[col]).move_to([1.0, e.get_y(), 0])
                         for i, col, e in ((1, 'r', k[0]), (2, 'b', k[1]))])
        self.say('Around mesh one we rise through the source, then drop across R one and R two.',
                 FadeIn(names[0]), Write(k[0]), Indicate(i1, color=COLORS['r'], scale_factor=1.2), run_time=2)
        self.say('Around mesh two there are only the three resistors.',
                 FadeIn(names[1]), Write(k[1]), Indicate(i2, color=COLORS['b'], scale_factor=1.2), run_time=2)

        # Step 3
        o = self.pair(('V_S', '-', 'r:I_1', 'R_1', '-', '(', 'r:I_1', '-', 'b:I_2', ')', 'R_2', '=', '0'),
                      ('-', '(', 'b:I_2', '-', 'r:I_1', ')', 'R_2', '-', 'b:I_2', 'R_3', '-', 'b:I_2', 'R_4',
                       '=', '0'), y=-0.8, x=6.35)
        self.say("Step three: use Ohm's law. R one only carries I one.", *self.step(3),
                 Write(o[0][:4]))
        self.say('But R two carries both currents. In mesh one, its current is I one minus I two.',
                 Indicate(c.r2.body, color=COLORS['y']), Write(o[0][4:]), run_time=2)
        self.say('In mesh two it is the other way around: I two minus I one.',
                 Write(o[1][:7]), run_time=2)
        self.say('R three and R four only carry I two.', Write(o[1][7:]))
        self.move_up(k, o)

        # Step 4
        g = self.pair((r'(R_1 + R_2)', 'r:I_1', '-', 'R_2', 'b:I_2', '=', 'V_S'),
                      ('R_2', 'r:I_1', '-', r'(R_2 + R_3 + R_4)', 'b:I_2', '=', '0'), y=-0.8)
        self.say('Step four: multiply out, and collect the terms for each current.', *self.step(4),
                 Write(g[0]), Write(g[1]), run_time=3)
        self.move_up(o, g)

        # Step 5
        n = self.pair(('30' + OHM, 'r:I_1', '-', '24' + OHM, 'b:I_2', '=', '21' + V),
                      ('24' + OHM, 'r:I_1', '-', '48' + OHM, 'b:I_2', '=', '0' + V), y=-0.8, x=5.5, size=38)
        self.say('Step five: plug in the values. This is a linear system, like the ones in chapter six.',
                 *self.step(5), Write(n[0]), Write(n[1]), run_time=3)
        self.move_up(g, n)
        s = stack(eq('r:I_1', '=', 'r:1.167' + A, size=42),
                  eq('b:I_2', '=', r'b:583.3~\text{mA}', size=42), top=-0.7, x=2.9, gap=0.75)
        self.say('Solve it any way you like. I one is one point one six seven amps, '
                 'and I two is exactly half of that.', Write(s[0]), Write(s[1]), run_time=2)
        va = eq('V_A', '=', '(', 'r:I_1', '-', 'b:I_2', ')', 'R_2', '=', 'y:14' + V, size=42)
        va.shift(np.array([2.9, -2.3, 0]) - va[1].get_center())
        self.say('V sub A is the voltage across R two, and the current through R two is I one minus I two.',
                 Indicate(c.r2.body, color=COLORS['y']), Write(va[:8]), run_time=2)
        self.say('That gives fourteen volts, the same as before.', Write(va[8:]),
                 Indicate(c.node, color=COLORS['y'], scale_factor=1.5))
        vb = eq('V_{R4}', '=', 'b:I_2', 'R_4', '=', 'y:5.833' + V, size=42)
        vb.shift(np.array([2.9, -3.1, 0]) - vb[1].get_center())
        self.say('And now every other value is easy. The voltage across R four is just I two times R four.',
                 Indicate(c.r4.body, color=COLORS['y']), Write(vb), run_time=2)
        self.finish()


class MultipleSources(BookScene):
    def construct(self):
        self.title('Mesh Analysis with Multiple Sources')

        x, x1, x2, y, top = -5.6, -3, -0.4, -2, 1.3
        vs1 = source([x, y], [x, top], 'V_{S1}', '12' + V, side=LEFT, size=32, buff=0.1)
        r1 = resistor([x, top], [x1, top], 'R_1', '6' + OHM)
        r2 = resistor([x1, top], [x1, y], 'R_2', '12' + OHM, side=RIGHT, size=29, buff=0.28)
        r3 = resistor([x1, top], [x2, top], 'R_3', '12' + OHM)
        vs2 = source([x2, y], [x2, top], 'V_{S2}', '8' + V, side=RIGHT, size=32, buff=0.1)
        a = node([x1, top], 'A')
        c = VGroup(vs1, r1, r2, r3, vs2, wire([x, y], [x2, y]), ground([x1, y]), a)
        self.say('This circuit has two sources. The steps do not change at all.', FadeIn(c))

        mid = (y + top)/2
        i1 = mesh_current([(x + x1)/2 + 0.1, mid], 'I_1', COLORS['r'], radius=0.42, size=36)
        i2 = mesh_current([x2 - 0.97, mid + 0.1], 'I_2', COLORS['b'], radius=0.34, clockwise=False, size=32)
        self.say('To keep it interesting, I one goes clockwise, but I two goes counterclockwise.',
                 Create(i1.arc), FadeIn(i1.label), Create(i2.arc), FadeIn(i2.label), run_time=2)
        red = VGroup(polarity(r1, DOWN, COLORS['r']), polarity(r2, LEFT, COLORS['r']))
        blue = VGroup(polarity(r3, DOWN, COLORS['b'], flip=True), polarity(r2, RIGHT, COLORS['b']))
        self.say('Now both currents flow down through R two, so its signs are the same for both meshes.',
                 FadeIn(red), FadeIn(blue), Indicate(r2.body, color=COLORS['y']), run_time=2)

        e = stack(eq('V_{S1}', '-', 'r:I_1', 'R_1', '-', '(', 'r:I_1', '+', 'b:I_2', ')', 'R_2', '=', '0', size=36),
                  eq('V_{S2}', '-', 'b:I_2', 'R_3', '-', '(', 'r:I_1', '+', 'b:I_2', ')', 'R_2', '=', '0', size=36),
                  top=2.1, x=6.3, gap=0.8)
        self.say('In both equations, the current through R two is I one plus I two.',
                 Write(e[0]), Write(e[1]), run_time=3)
        n = stack(eq('18' + OHM, 'r:I_1', '+', '12' + OHM, 'b:I_2', '=', '12' + V, size=40),
                  eq('12' + OHM, 'r:I_1', '+', '24' + OHM, 'b:I_2', '=', '8' + V, size=40),
                  top=0.2, x=5.1, gap=0.8)
        self.say('Group the terms and plug in the values.', Write(n[0]), Write(n[1]), run_time=2)
        s = stack(eq('r:I_1', '=', r'r:\tfrac{2}{3}' + A, size=42), eq('b:I_2', '=', 'b:0' + A, size=42),
                  top=-1.4, x=2.6, gap=0.8)
        self.say('I one is two thirds of an amp, and I two is zero.', Write(s[0]), Write(s[1]))
        va = eq('V_A', '=', r'\tfrac{2}{3}' + A, r'\times', '12' + OHM, '=', 'y:8' + V, size=42)
        va.shift(np.array([2.6, -3.0, 0]) - va[1].get_center())
        self.say('So V sub A is two thirds times twelve: eight volts.', Write(va))
        self.say('That explains the zero. Both ends of R three are at eight volts, '
                 'so no current flows through it.',
                 Indicate(r3.body, color=COLORS['y']), Indicate(vs2.body, color=COLORS['y']), run_time=2)
        self.clear_all()

        # Three meshes
        x, x1, x2, y, m, top = -5.9, -3.1, -0.3, -2.8, 0.1, 2.1
        r1 = resistor([x, y], [x, m], 'R_1', r'9~\text{k}\Omega', side=LEFT, size=28, buff=0.1)
        v1 = source([x, m], [x1, m], 'V_1', '', side=UP, size=28, buff=0.1)
        v1.add(MathTex('6' + V, font_size=28).next_to(v1.body, DOWN, buff=0.1))
        r4 = resistor([x1, m], [x2, m], 'R_4', r'', side=UP, size=28, buff=0.12)
        r4.add(MathTex(r'6~\text{k}\Omega', font_size=28).next_to(r4.body, DOWN, buff=0.12))
        r5 = resistor([x2, m], [x2, y], 'R_5', r'12~\text{k}\Omega', side=RIGHT, size=28, buff=0.1)
        r3 = resistor([x1, m], [x1, y], 'R_3', r'6~\text{k}\Omega', side=RIGHT, size=28, buff=0.12)
        centre = (x + x2)/2
        r2 = resistor([centre - 1, top], [centre + 1, top], 'R_2', r'4~\text{k}\Omega', side=UP, size=28,
                      buff=0.1)
        wires = VGroup(wire([x, m], [x, top], [centre - 1, top]), wire([centre + 1, top], [x2, top], [x2, m]),
                       wire([x, y], [x2, y]))
        c3 = VGroup(r1, v1, r4, r5, r3, r2, wires)
        low = (y + m)/2 - 0.25
        m1 = mesh_current([(x + x1)/2, low], 'I_1', COLORS['r'], radius=0.42, size=34)
        m2 = mesh_current([(x1 + x2)/2 + 0.45, low], 'I_2', COLORS['b'], radius=0.42, size=34)
        m3 = mesh_current([centre, (m + top)/2], 'I_3', COLORS['o'], radius=0.4, size=34)
        self.say('What about a bigger circuit? This one has three meshes.', FadeIn(c3))
        self.say('So we need three mesh currents, and three K V L equations.',
                 *[Create(q.arc) for q in (m1, m2, m3)], *[FadeIn(q.label) for q in (m1, m2, m3)],
                 run_time=2)
        size = 34
        k = r'~\text{k}\Omega'
        q = stack(eq('-15' + k, 'r:I_1', '+', '6' + k, 'b:I_2', '=', '-6' + V, size=size),
                  eq('6' + k, 'r:I_1', '-', '24' + k, 'b:I_2', '+', '6' + k, 'o:I_3', '=', '0' + V, size=size),
                  eq('6' + k, 'b:I_2', '-', '10' + k, 'o:I_3', '=', '6' + V, size=size),
                  top=1.9, x=5.6, gap=0.85)
        self.say('The steps are the same. Each mesh gives one equation.',
                 LaggedStart(*[Write(row) for row in q], lag_ratio=0.4), run_time=3)
        ua = r'~\mu\text{A}'
        r = stack(eq('r:I_1', '=', 'r:373.33' + ua, size=40), eq('b:I_2', '=', 'b:-66.67' + ua, size=40),
                  eq('o:I_3', '=', 'o:-640.00' + ua, size=40), top=-1.0, x=3.0, gap=0.75)
        self.say('Three equations, three unknowns, and a matrix does the rest.',
                 LaggedStart(*[Write(row) for row in r], lag_ratio=0.3), run_time=2)
        self.say('The minus signs just mean that I two and I three really flow the other way.',
                 Indicate(r[1], color=COLORS['b']), Indicate(r[2], color=COLORS['o']))
        self.finish()


MA = r'~\text{mA}'


def count(kcl, kvl, unknowns):
    """How many equations of each kind there are, and the unknowns they must match."""
    return eq(rf'\text{{{kcl} KCL}}', '+', rf'\text{{{kvl} KVL}}', '=',
              rf'\text{{{unknowns} unknowns}}', size=38)


def with_parts(circuit, **parts):
    """Give a drawing names for its parts, so a scene can point at them."""
    for name, part in parts.items():
        setattr(circuit, name, part)
    return circuit


def single_source_circuit():
    """A 5 A source that only one mesh current flows through."""
    x, x1, x2, y, top = -5.6, -3, -0.4, -2, 1.3
    vs = source([x, y], [x, top], 'V_S', '10' + V, side=LEFT, size=32, buff=0.12)
    r1 = resistor([x, top], [x1, top], 'R_1', '4' + OHM)
    r2 = resistor([x1, top], [x1, y], 'R_2', '6' + OHM, side=RIGHT, size=29, buff=0.28)
    r3 = resistor([x1, top], [x2, top], 'R_3', '3' + OHM)
    cs = current_source([x2, y], [x2, top], 'I_S', '5' + A, side=RIGHT, size=32, buff=0.12)
    c = VGroup(vs, r1, r2, r3, cs, wire([x, y], [x2, y]))
    mid = (y + top)/2
    i1 = mesh_current([(x + x1)/2, mid], 'I_1', COLORS['b'], radius=0.42, size=36)
    i2 = mesh_current([x2 - 0.97, mid + 0.1], 'I_2', COLORS['r'], radius=0.34, size=32)
    return with_parts(c, r1=r1, r2=r2, cs=cs, i1=i1, i2=i2)


def super_mesh_circuit():
    """A 6 A source between two meshes, and the loop around both."""
    x, x1, x2, y, m, top = -5.6, -3, -0.4, -2.5, -0.4, 1.6
    vs = source([x, y], [x, top], 'V_S', '20' + V, side=LEFT, size=32, buff=0.12)
    r1 = resistor([x, top], [x1, top], 'R_1', '6' + OHM)
    r3 = resistor([x1, top], [x2, top], 'R_3', '10' + OHM)
    r4 = resistor([x2, top], [x2, y], 'R_4', '4' + OHM, side=RIGHT, size=29)
    r2 = resistor([x1, top], [x1, m], 'R_2', '2' + OHM, side=RIGHT, size=27, buff=0.15)
    cs = current_source([x1, y], [x1, m], 'I_S', '6' + A, side=RIGHT, size=27, buff=0.12)
    c = VGroup(vs, r1, r2, r3, r4, cs, wire([x, y], [x2, y]))
    i1 = mesh_current([x + 1.35, -0.4], 'I_1', COLORS['b'], radius=0.42, size=36)
    i2 = mesh_current([x2 - 1.05, -0.4], 'I_2', COLORS['r'], radius=0.36, size=34)
    d = 0.38
    path = loop_path([x + 0.65, y + d], [x + 0.65, top - d], [x2 - d, top - d], [x2 - d, y + d],
                     [x + 1.1, y + d])
    return with_parts(c, r1=r1, r3=r3, r4=r4, vs=vs, cs=cs, i1=i1, i2=i2, path=path)


def dependent_circuit():
    """A 3 V_x supply, controlled by the voltage across R2."""
    x, x1, x2, y, m, top = -5.6, -3, -0.4, -2.5, -0.4, 1.6
    r1 = resistor([x, y], [x, top], 'R_1', '6' + OHM, side=LEFT, size=29)
    r2 = resistor([x, top], [x1, top], 'R_2', '2' + OHM)
    r4 = resistor([x1, top], [x2, top], 'R_4', '8' + OHM)
    r3 = resistor([x1, top], [x1, m], 'R_3', '4' + OHM, side=RIGHT, size=27, buff=0.15)
    vs1 = source([x1, y], [x1, m], 'V_{S1}', '12' + V, side=RIGHT, size=27, buff=0.1)
    r5 = resistor([x2, top], [x2, m], 'R_5', '4' + OHM, side=RIGHT, size=29, buff=0.15)
    vs2 = source([x2, m], [x2, y], 'V_{S2}', '3V_x', side=RIGHT, size=29, buff=0.1, dependent=True)
    vx = VGroup(polarity(r2, DOWN, COLORS['y'], distance=0.35),
                MathTex('V_x', font_size=32, color=COLORS['y']).next_to(r2.body, DOWN, buff=0.14))
    c = VGroup(r1, r2, r3, r4, r5, vs1, vs2, wire([x, y], [x2, y]), vx)
    i1 = mesh_current([x + 1.3, -0.5], 'I_1', COLORS['b'], radius=0.42, size=36)
    i2 = mesh_current([x2 - 1.02, -0.5], 'I_2', COLORS['r'], radius=0.36, size=34)
    return with_parts(c, r1=r1, r2=r2, r3=r3, r4=r4, r5=r5, vs1=vs1, vs2=vs2, vx=vx, i1=i1, i2=i2)


class CurrentSources(BookScene):
    def construct(self):
        self.title('Current Sources in Mesh Analysis')

        r = resistor([-5, 0.6], [-2, 0.6], 'R')
        ohm = eq('V', '=', 'I', 'R', size=48).next_to(r, DOWN, buff=0.7)
        i = current_source([2, 0.6], [5, 0.6], 'I_S', side=UP)
        unknown = eq('V', '=', r'y:\;?', size=48).next_to(i.body, DOWN, buff=0.7)
        unknown.match_y(ohm)
        self.say("K V L adds up voltages. For a resistor, Ohm's law gives us the voltage.",
                 FadeIn(r), Write(ohm))
        self.say('But a current source only tells us its current. It can have any voltage across it.',
                 FadeIn(i), Write(unknown))
        self.say('So for each current source, we write a K C L equation instead.',
                 Indicate(i.body, color=COLORS['y']))
        self.say('Then we write K V L equations, until there is one equation for each unknown.')
        self.clear_all()

        c = single_source_circuit()
        r1, r2, cs, i1, i2 = c.r1, c.r2, c.cs, c.i1, c.i2
        self.say('Here is an example, with two mesh currents to find.', FadeIn(c),
                 FadeIn(i1), FadeIn(i2))
        plan = count(1, 1, 2).move_to([3.8, 2.3, 0])
        self.say('One current source means one K C L equation. That leaves one K V L.', Write(plan))
        self.say('Start with the source. Only I two flows through it, and it goes the opposite way.',
                 Indicate(cs.body, color=COLORS['y']), Indicate(i2, color=COLORS['r'], scale_factor=1.25))
        k = eq('r:I_2', '=', 'r:-5' + A, size=42)
        k.shift(np.array([2.9, 1.3, 0]) - equals(k).get_center())
        self.say('So I two is minus five amps. We are already halfway there.', Write(k))
        red = VGroup(polarity(r1, DOWN, COLORS['b']), polarity(r2, LEFT, COLORS['b']))
        self.say('For the K V L, mesh two is no use, because it contains the source. So use mesh one.',
                 FadeIn(red), Indicate(i1, color=COLORS['b'], scale_factor=1.25))
        v = stack(eq('V_S', '-', 'b:I_1', 'R_1', '-', '(', 'b:I_1', '-', 'r:I_2', ')', 'R_2', '=', '0',
                     size=36), top=0.3, x=6.2)
        self.say('We write it just as before.', Write(v[0]))
        n = stack(eq('10' + OHM, r'\,', 'b:I_1', '-', '6' + OHM, r'\,', 'r:I_2', '=', '10' + V, size=40),
                  top=-0.7, x=5.0)
        self.say('Group the terms, and plug in the values.', Write(n[0]))
        s = eq('b:I_1', '=', 'b:-2' + A, size=42)
        s.shift(np.array([2.9, -1.7, 0]) - equals(s).get_center())
        self.say('I two is minus five, so I one is minus two amps.',
                 Indicate(k, color=COLORS['r']), Write(s))
        self.say('Both answers are negative, so both currents really flow counterclockwise.')
        self.finish()


class SuperMesh(BookScene):
    def construct(self):
        self.title('Super-Meshes')

        c = super_mesh_circuit()
        cs, i1, i2, path = c.cs, c.i1, c.i2, c.path
        self.say('This time, the current source is between two meshes.',
                 FadeIn(c), FadeIn(i1), FadeIn(i2), run_time=2)
        plan = count(1, 1, 2).move_to([3.8, 2.3, 0])
        self.say('We still need one K C L and one K V L.', Write(plan))
        k = eq('-', 'b:I_1', '+', 'r:I_2', '=', '6' + A, size=42)
        k.shift(np.array([4.0, 1.3, 0]) - equals(k).get_center())
        self.say('Both currents flow through the source. I two goes with it, and I one goes against it.',
                 Indicate(cs.body, color=COLORS['y']), Write(k), run_time=2)
        self.say('Now for the K V L. Mesh one contains the source. But so does mesh two.',
                 Indicate(i1, color=COLORS['b'], scale_factor=1.25),
                 Indicate(i2, color=COLORS['r'], scale_factor=1.25))
        self.say('So go around both meshes together. This loop misses the source completely.',
                 Create(path[0]), FadeIn(path[1]), run_time=3)
        self.say('The two meshes together are called a super-mesh.')
        v = eq('V_S', '-', 'b:I_1', 'R_1', '-', 'r:I_2', 'R_3', '-', 'r:I_2', 'R_4', '=', '0', size=38)
        v.shift(np.array([5.9, 0.3, 0]) - equals(v).get_center())
        self.say('The loop crosses R one, which carries I one. Then R three and R four, which carry I two.',
                 Write(v), run_time=3)
        n = eq('6' + OHM, r'\,', 'b:I_1', '+', '14' + OHM, r'\,', 'r:I_2', '=', '20' + V, size=40)
        n.shift(np.array([5.0, -0.7, 0]) - equals(n).get_center())
        self.say('Group the terms, and plug in the values.', Write(n))
        s = stack(eq('b:I_1', '=', 'b:-3.2' + A, size=42), eq('r:I_2', '=', 'r:2.8' + A, size=42),
                  top=-1.7, x=2.9, gap=0.8)
        self.say('I one is minus three point two amps, and I two is two point eight amps.',
                 Write(s[0]), Write(s[1]))
        self.say('As a check, they differ by six amps, just as the source says.',
                 Indicate(k, color=COLORS['y']))
        self.clear_all()

        # Three meshes, with the source between the first and the third
        x, x1, x2, y, m, top = -5.7, -3.1, -0.5, -3.0, -0.1, 2.3
        low = -1.55
        small = dict(size=27, buff=0.12)
        vs = source([x, y], [x, top], 'V_S', '6' + V, side=LEFT, **small)
        r1 = resistor([x1, top], [x1, m], 'R_1', '2' + OHM, side=RIGHT, **small)
        r2 = resistor([x2, top], [x2, m], 'R_2', '2' + OHM, side=RIGHT, **small)
        r3 = resistor([x1, m], [x2, m], r'R_3~~4~\Omega', '', side=UP, **small)
        cs = current_source([x1, m], [x1, low], 'I_S', '6' + A, side=RIGHT, **small)
        r4 = resistor([x1, low], [x1, y], 'R_4', '1' + OHM, side=RIGHT, **small)
        r5 = resistor([x2, m], [x2, y], 'R_5', '8' + OHM, side=RIGHT, **small)
        c = VGroup(vs, r1, r2, r3, cs, r4, r5, wire([x, top], [x2, top]), wire([x, y], [x2, y]))
        i1 = mesh_current([x + 1.45, -0.35], 'I_1', COLORS['b'], radius=0.4, size=34)
        i2 = mesh_current([x2 - 1.0, 1.35], 'I_2', COLORS['r'], radius=0.4, size=34)
        i3 = mesh_current([x2 - 0.98, -1.6], 'I_3', COLORS['o'], radius=0.34, size=32)
        self.say('With more meshes, the super-mesh may be only part of the circuit.',
                 FadeIn(c), FadeIn(i1), FadeIn(i2), FadeIn(i3), run_time=2)
        d = 0.3
        path = loop_path([x + 0.65, y + 0.14], [x + 0.65, top - d], [x1 - 0.35, top - d], [x1 - 0.35, m - 0.17],
                         [x2 - 0.32, m - 0.17], [x2 - 0.32, y + 0.14], [x + 1.1, y + 0.14])
        self.say('Here the source is between I one and I three, so go around those two meshes.',
                 Create(path[0]), FadeIn(path[1]), run_time=3)
        plan = count(1, 2, 3).move_to([3.9, 2.3, 0])
        e = stack(eq('b:I_1', '-', 'o:I_3', '=', '6' + A, size=34),
                  eq('V_S', '-', '(', 'b:I_1', '-', 'r:I_2', ')', 'R_1', '-', '(', 'o:I_3', '-', 'r:I_2',
                     ')', 'R_3', '-', 'o:I_3', 'R_5', '=', '0', size=32),
                  eq('-', '(', 'r:I_2', '-', 'b:I_1', ')', 'R_1', '-', 'r:I_2', 'R_2', '-', '(',
                     'r:I_2', '-', 'o:I_3', ')', 'R_3', '=', '0', size=32), top=1.3, x=6.35, gap=0.9)
        e[0].set_x(plan.get_x())
        self.say('That gives one K C L for the source, and one K V L around the super-mesh.',
                 Write(plan), Write(e[0]), Write(e[1]), run_time=3)
        self.say('The third equation is an ordinary K V L around mesh two.', Write(e[2]),
                 Indicate(i2, color=COLORS['r'], scale_factor=1.25), run_time=2)
        s = stack(eq('b:I_1', '=', 'b:6.316' + A, size=40), eq('r:I_2', '=', 'r:1.737' + A, size=40),
                  eq('o:I_3', '=', 'o:315.8' + MA, size=40), top=-1.4, x=3.2, gap=0.75)
        self.say('Three equations and three unknowns, so we can solve for all the mesh currents.',
                 LaggedStart(*[Write(q) for q in s], lag_ratio=0.3), run_time=2)
        self.finish()


class DependentSupplies(BookScene):
    def construct(self):
        self.title('Mesh Analysis with Dependent Supplies')

        c = dependent_circuit()
        vs2, vx, i1, i2 = c.vs2, c.vx, c.i1, c.i2
        self.say('A dependent supply is controlled by a voltage or a current somewhere else in the circuit.',
                 FadeIn(c), run_time=2)
        self.say('The diamond is a voltage supply. It gives three times V sub X, the voltage across R two.',
                 Indicate(vs2, color=COLORS['y']), Indicate(vx, color=COLORS['y']), run_time=2)
        plan = count(0, 2, 2).move_to([3.9, 2.4, 0])
        self.say('There are no current supplies here, so we need two K V L equations.',
                 FadeIn(i1), FadeIn(i2), Write(plan))
        control = eq('y:V_x', '=', 'b:I_1', 'R_2', '=', '2' + OHM, r'\,', 'b:I_1', size=40)
        control.shift(np.array([2.6, 1.5, 0]) - equals(control).get_center())
        self.say('But first, write V sub X using the mesh currents. Only I one flows through R two.',
                 Indicate(i1, color=COLORS['b'], scale_factor=1.25), Write(control), run_time=2)
        first = eq('-', 'b:I_1', 'R_1', '-', 'b:I_1', 'R_2', '-', '(', 'b:I_1', '-', 'r:I_2', ')', 'R_3',
                   '-', 'V_{S1}', '=', '0', size=31)
        first.shift(np.array([6.35, 0.6, 0]) - equals(first).get_center())
        self.say('Mesh one does not contain the diamond, so this is the usual kind of K V L.',
                 Write(first), run_time=2)
        second = eq('V_{S1}', '-', '(', 'r:I_2', '-', 'b:I_1', ')', 'R_3', '-', 'r:I_2', 'R_4', '-',
                    'r:I_2', 'R_5', '+', '3', 'y:V_x', '=', '0', size=31)
        second.shift(np.array([6.35, -0.2, 0]) - equals(second).get_center())
        self.say('Mesh two does contain it. We cross it from minus to plus, so add three V sub X.',
                 Write(second), Indicate(vs2, color=COLORS['y']), run_time=2)
        swap = eq('3', 'y:V_x', '=', '3', '(', '2' + OHM, r'\,', 'b:I_1', ')', '=', '6' + OHM, r'\,',
                  'b:I_1', size=36)
        swap.shift(np.array([2.6, -1.1, 0]) - equals(swap).get_center())
        self.say('Now replace V sub X. Three V sub X is the same as six I one.',
                 TransformFromCopy(control, swap), run_time=2)
        n = stack(eq('-12' + OHM, r'\,', 'b:I_1', '+', '4' + OHM, r'\,', 'r:I_2', '=', '12' + V, size=36),
                  eq('10' + OHM, r'\,', 'b:I_1', '-', '16' + OHM, r'\,', 'r:I_2', '=', '-12' + V, size=36),
                  top=-1.05, x=5.1, gap=0.7)
        self.play(FadeOut(swap), run_time=0.5)
        self.say('With that done, both equations contain only numbers and mesh currents.',
                 Write(n[0]), Write(n[1]), run_time=2)
        s = stack(eq('b:I_1', '=', 'b:-947.4' + MA, size=40), eq('r:I_2', '=', 'r:157.9' + MA, size=40),
                  top=-2.5, x=3.2, gap=0.7)
        self.say('And we solve them as usual.', Write(s[0]), Write(s[1]))
        self.say('The only new step was to write V sub X using the mesh currents.',
                 Indicate(control, color=COLORS['y']))
        self.finish()


class SuperDuperLoop(BookScene):
    def construct(self):
        self.title('The Super-Duper Loop')

        xs, y, top = (-5.4, -1.9, 1.6, 5.1), 0.0, 2.3
        small = dict(size=28, buff=0.12)
        K = r'~\text{k}\Omega'
        vs1 = source([xs[0], y], [xs[0], top], 'V_{S1}', '100' + V, side=LEFT, **small)
        r1 = resistor([xs[0], top], [xs[1], top], r'R_1~~4~\text{k}\Omega', '', **small)
        r2 = resistor([xs[1], top], [xs[2], top], r'R_2~~8~\text{k}\Omega', '', **small)
        r3 = resistor([xs[2], top], [xs[3], top], r'R_3~~2~\text{k}\Omega', '', **small)
        vs2 = source([xs[3], y], [xs[3], top], 'V_{S2}', '40' + V, side=RIGHT, **small)
        is1 = current_source([xs[1], y], [xs[1], top], 'I_{S1}', '4' + MA, side=RIGHT, **small)
        is2 = current_source([xs[2], top], [xs[2], y], 'I_{S2}', '2I_x', side=RIGHT, dependent=True, **small)
        ix = current_arrow(r1, 'I_x', UP, at=0.2, size=30, color=COLORS['y'])
        c = VGroup(vs1, r1, r2, r3, vs2, is1, is2, wire([xs[0], y], [xs[3], y]), ix)
        mid = (y + top)/2
        i1 = mesh_current([-3.55, mid], 'I_1', COLORS['b'], radius=0.42, size=34)
        i2 = mesh_current([0.15, mid], 'I_2', COLORS['r'], radius=0.42, size=34)
        i3 = mesh_current([3.5, mid], 'I_3', COLORS['o'], radius=0.42, size=34)
        self.say('This circuit has two current supplies, and one of them is a dependent supply.',
                 FadeIn(c), FadeIn(i1), FadeIn(i2), FadeIn(i3), run_time=2)
        plan = count(2, 1, 3).move_to([0, -0.75, 0])
        self.say('Two current supplies give two K C L equations. With three unknowns, that leaves one K V L.',
                 Write(plan))
        k1 = eq('-', 'b:I_1', '+', 'r:I_2', '=', '4' + MA, size=38)
        k1.shift(np.array([-3.6, -1.6, 0]) - equals(k1).get_center())
        self.say('The first supply is between I one and I two.', Indicate(is1.body, color=COLORS['y']),
                 Write(k1))
        k2 = eq('r:I_2', '-', 'o:I_3', '=', '2', 'y:I_x', '=', '2', 'b:I_1', size=38)
        k2.shift(np.array([2.9, -1.6, 0]) - equals(k2).get_center())
        self.say('The second is between I two and I three. Its current is two times I sub X.',
                 Indicate(is2.body, color=COLORS['y']), Write(k2[:6]))
        self.say('And I sub X is just I one.', Indicate(ix, color=COLORS['y']), Write(k2[6:]))
        self.say('But where can the K V L go? Every mesh contains a current supply.',
                 Indicate(is1.body, color=COLORS['y']), Indicate(is2.body, color=COLORS['y']))
        d = 0.28
        half = lambda a, b, col: loop_path([a + 0.6, y + d], [a + 0.6, top - d], [b - 0.55, top - d],
                                           [b - 0.55, y + d], [a + 1.0, y + d], color=col)
        one, two = half(xs[0], xs[2], COLORS['d']), half(xs[1] + 0.75, xs[3], COLORS['d'])
        self.say('A super-mesh of one and two runs into the second supply.',
                 Create(one[0]), FadeIn(one[1]), Indicate(is2.body, color=COLORS['y']), run_time=2)
        self.say('And a super-mesh of two and three runs into the first.', FadeOut(one),
                 Create(two[0]), FadeIn(two[1]), Indicate(is1.body, color=COLORS['y']), run_time=2)
        whole = half(xs[0], xs[3], COLORS['g'])
        self.say('So go around all three. Some students call this the super-duper loop.', FadeOut(two),
                 Create(whole[0]), FadeIn(whole[1]), run_time=3)
        v = eq('V_{S1}', '-', 'b:I_1', 'R_1', '-', 'r:I_2', 'R_2', '-', 'o:I_3', 'R_3', '-', 'V_{S2}',
               '=', '0', size=38).move_to([0, -2.35, 0])
        self.say('It crosses all three resistors, and each one carries a single mesh current.',
                 Write(v), run_time=2)
        n = eq('4' + K, r'\,', 'b:I_1', '+', '8' + K, r'\,', 'r:I_2', '+', '2' + K, r'\,', 'o:I_3', '=',
               '60' + V, size=38).move_to(v)
        self.say('Plug in the values. One hundred volts minus forty leaves sixty.',
                 FadeOut(v), FadeIn(n), run_time=1.5)
        s = VGroup(eq('b:I_1', '=', 'b:2' + MA, size=42), eq('r:I_2', '=', 'r:6' + MA, size=42),
                   eq('o:I_3', '=', 'o:2' + MA, size=42)).arrange(RIGHT, buff=1.3).move_to([0, -3.15, 0])
        self.say('Solve the three equations. I one is two milliamps, I two is six, and I three is two.',
                 LaggedStart(*[Write(q) for q in s], lag_ratio=0.3), run_time=2)
        self.say('As a check, six minus two is four, which is twice I one.', Indicate(k2, color=COLORS['y']))
        self.finish()


class System(VGroup):
    """A matrix equation that starts empty and is filled in one entry at a time.

    Entries use the same color letters as eq(). Row labels go on the left.
    """

    def __init__(self, labels, rows, unknowns, constants, at, size=36, h_buff=1.05):
        super().__init__()
        self.a = matrix(rows, size=size, h_buff=h_buff, v_buff=0.75)
        self.x = matrix([[u] for u in unknowns], size=size, v_buff=0.75, align=ORIGIN)
        self.b = matrix([[c] for c in constants], size=size, v_buff=0.75)
        self.equal = MathTex('=', font_size=size)
        line = VGroup(self.a, self.x, self.equal, self.b).arrange(RIGHT, buff=0.15)
        columns = len(unknowns)
        self.entries = [self.a.get_entries()[i*columns:(i + 1)*columns] for i in range(len(rows))]
        self.labels = VGroup(*[Tex(text, font_size=28, color=GRAY_A) for text in labels])
        for label, row in zip(self.labels, self.entries):
            label.next_to(self.a, LEFT, buff=0.2).set_y(VGroup(*row).get_y())
        self.add(line, self.labels)
        self.move_to(at)

    def empty(self):
        """What to show before any numbers go in."""
        return [FadeIn(self.labels), FadeIn(self.a.get_brackets()), FadeIn(self.x), FadeIn(self.equal),
                FadeIn(self.b.get_brackets())]

    def enter(self, row, column):
        return FadeIn(self.entries[row][column], scale=1.6)

    def right(self, row):
        return FadeIn(self.b.get_entries()[row], scale=1.6)

    def row(self, row):
        return [self.enter(row, i) for i in range(len(self.entries[row]))] + [self.right(row)]


def point_at(*parts):
    """Flash the symbols of some parts in yellow."""
    return [Indicate(p.body, color=COLORS['y'], scale_factor=1.35) for p in parts]


class TheShortcut(BookScene):
    def construct(self):
        self.title('The Shortcut')

        c = toy_circuit(x=-5.6, y=-2, width=2.6)
        x, x1, x2, y, top = c.corners
        mid = (y + top)/2
        i1 = mesh_current([(x + x1)/2, mid], 'I_1', COLORS['r'], radius=0.45)
        i2 = mesh_current([x2 - 0.98, mid], 'I_2', COLORS['b'], radius=0.34, size=32)
        self.say('With practice, you can skip the algebra, and write the matrix straight from the circuit.',
                 FadeIn(c), run_time=2)
        self.say('There is one rule. All the mesh currents must go the same way. Here, both are clockwise.',
                 Create(i1.arc), FadeIn(i1.label), Create(i2.arc), FadeIn(i2.label), run_time=2)
        m = System(['KVL $I_1$', 'KVL $I_2$'], [['30', '-24'], ['-24', '48']], ['r:I_1', 'b:I_2'],
                   ['21', '0'], at=[3.8, 0.9, 0])
        self.say('We will write two K V L equations, so the matrix has two rows. Each row is one mesh.',
                 *m.empty())

        def ask(text, old=None):
            new = Tex(text, font_size=30, color=COLORS['y']).move_to([3.8, 2.4, 0])
            return new, [FadeIn(new)] + ([FadeOut(old)] if old else [])

        q, show = ask('Resistors in mesh 1 with $I_1$: add them')
        self.say('Go around mesh one. Which resistors carry I one? R one and R two. '
                 'Six plus twenty-four is thirty.', *show, *point_at(c.r1, c.r2), m.enter(0, 0), run_time=2.5)
        q, show = ask('Resistors in mesh 1 with $I_2$: subtract them', q)
        self.say('Which of them also carry I two? Only R two. This time it is negative: minus twenty-four.',
                 *show, *point_at(c.r2), m.enter(0, 1), run_time=2.5)
        q, show = ask('Voltage rises in mesh 1', q)
        self.say('Then the sources. Going clockwise, V S is a rise, so enter plus twenty-one.',
                 *show, *point_at(c.vs), m.right(0), run_time=2.5)
        q, show = ask('The same questions for mesh 2', q)
        self.say('Now mesh two. It shares R two with I one, so enter minus twenty-four.',
                 *show, *point_at(c.r2), m.enter(1, 0), run_time=2.5)
        self.say('R two, R three and R four all carry I two. They add up to forty-eight.',
                 *point_at(c.r2, c.r3, c.r4), m.enter(1, 1), run_time=2.5)
        self.say('There are no sources in this mesh, so enter zero.', m.right(1))
        s = stack(eq('r:I_1', '=', 'r:1.167' + A, size=42), eq('b:I_2', '=', r'b:583.3~\text{mA}', size=42),
                  top=-1.0, x=3.3, gap=0.8)
        self.say('Solve it, and the mesh currents are the same as before.', FadeOut(q), Write(s[0]),
                 Write(s[1]))
        diagonal = [m.entries[0][0], m.entries[1][1]]
        others = [m.entries[0][1], m.entries[1][0]]
        self.say('There is a pattern here. The numbers on the diagonal are positive.',
                 *[Indicate(e, color=COLORS['y'], scale_factor=1.4) for e in diagonal])
        self.say('The other two are negative, and they match, because both meshes share R two.',
                 *[Indicate(e, color=COLORS['y'], scale_factor=1.4) for e in others])
        self.finish()


class ShortcutCurrentSources(BookScene):
    def construct(self):
        self.title('The Shortcut with Current Sources')

        c = single_source_circuit()
        self.say('The shortcut works with current sources too. The questions just change a little.',
                 FadeIn(c), FadeIn(c.i1), FadeIn(c.i2))
        m = System(['KVL $I_1$', 'KCL $I_S$'], [['10', '-6'], ['0', '-1']], ['b:I_1', 'r:I_2'],
                   ['10', '5'], at=[3.8, 1.3, 0])
        self.say('This circuit needs one K V L and one K C L, so there is a row for each.', *m.empty())
        self.say('The K V L row is filled in just as before: ten, minus six, and ten volts.',
                 LaggedStart(*m.row(0), lag_ratio=0.5), run_time=2.5)
        self.say('For the K C L row, ask: does I one flow through the source? No, so enter zero.',
                 *point_at(c.cs), m.enter(1, 0), run_time=2)
        self.say('Does I two? Yes, but it goes against the source, so enter minus one.',
                 Indicate(c.i2, color=COLORS['r'], scale_factor=1.25), m.enter(1, 1), run_time=2)
        self.say('On the right, enter the current of the source: five amps.', m.right(1))
        s = stack(eq('b:I_1', '=', 'b:-2' + A, size=42), eq('r:I_2', '=', 'r:-5' + A, size=42),
                  top=-0.8, x=3.3, gap=0.8)
        self.say('I one is minus two amps, and I two is minus five, as before.', Write(s[0]), Write(s[1]))
        self.clear_all()

        c = super_mesh_circuit()
        m = System(['Super KVL', 'KCL $I_S$'], [['6', '14'], ['-1', '1']], ['b:I_1', 'r:I_2'],
                   ['20', '6'], at=[3.8, 1.3, 0])
        self.say('If two mesh currents share the source, the K V L goes around the super-mesh.',
                 FadeIn(c), FadeIn(c.i1), FadeIn(c.i2), *m.empty(), run_time=1.5)
        self.play(Create(c.path[0]), FadeIn(c.path[1]), run_time=1.5)
        self.say('Follow the loop. R one carries I one, so enter six.',
                 *point_at(c.r1), m.enter(0, 0))
        self.say('R three and R four carry I two, so enter fourteen.',
                 *point_at(c.r3, c.r4), m.enter(0, 1))
        self.say('Both are positive, because both currents go the same way as the loop.',
                 *[Indicate(e, color=COLORS['y'], scale_factor=1.4) for e in m.entries[0]])
        self.say('And the source is a rise of twenty volts.', *point_at(c.vs), m.right(0))
        self.say('In the K C L row, I one goes against the source, and I two goes with it. '
                 'So: minus one, plus one, and six amps.', *point_at(c.cs),
                 LaggedStart(*m.row(1), lag_ratio=0.5), run_time=3)
        s = stack(eq('b:I_1', '=', 'b:-3.2' + A, size=42), eq('r:I_2', '=', 'r:2.8' + A, size=42),
                  top=-0.8, x=3.3, gap=0.8)
        self.say('The answers are the same again: minus three point two amps, and two point eight amps.',
                 Write(s[0]), Write(s[1]))
        self.finish()


class AdvancedShortcut(BookScene):
    def construct(self):
        self.title('The Advanced Shortcut')

        c = dependent_circuit()
        self.say('With a dependent supply, the shortcut is easier to get wrong. '
                 'Being right matters more than being fast.', FadeIn(c), FadeIn(c.i1), FadeIn(c.i2),
                 run_time=2)
        m = System(['KVL $I_1$', 'KVL $I_2$', '$V_x$'],
                   [['12', '-4', '0'], ['-4', '16', '-3'], ['2', '0', '-1']],
                   ['b:I_1', 'r:I_2', 'y:V_x'], ['-12', '12', '0'], at=[3.75, 1.2, 0], size=34, h_buff=0.85).scale(0.9)
        self.say('There are two ways to do it. The first is to make V sub X a third unknown.', *m.empty(),
                 Indicate(c.vx, color=COLORS['y']))
        self.say('The row for mesh one is the usual kind: twelve, minus four, zero, and minus twelve.',
                 LaggedStart(*m.row(0), lag_ratio=0.5), run_time=3)
        self.say('In mesh two, the first two numbers are found as usual: minus four, and sixteen.',
                 m.enter(1, 0), m.enter(1, 1))
        self.say('The diamond is a rise of three V sub X. On the left side, that becomes minus three.',
                 *point_at(c.vs2), m.enter(1, 2), run_time=2)
        self.say('And V S one is a rise of twelve volts.', *point_at(c.vs1), m.right(1))
        rule = eq('y:V_x', '=', '2', 'b:I_1', r'\quad\Rightarrow\quad', '2', 'b:I_1', '-', 'y:V_x', '=', '0',
                  size=38).move_to([3.85, -0.7, 0])
        self.say('The last row says that V sub X is two I one. So: two, zero, minus one, and zero.',
                 Write(rule), LaggedStart(*m.row(2), lag_ratio=0.5), run_time=3)
        s = stack(eq('b:I_1', '=', 'b:-947.4' + MA, size=38), eq('r:I_2', '=', 'r:157.9' + MA, size=38),
                  eq('y:V_x', '=', 'y:-1.895' + V, size=38), top=-1.5, x=3.4, gap=0.65)
        self.say('Solving the system gives all three unknowns at once.',
                 *[Write(q) for q in s])
        self.play(FadeOut(m, rule, s), run_time=0.7)

        m = System(['KVL $I_1$', 'KVL $I_2$'], [['12', '-4'], ['10', '-16']], ['b:I_1', 'r:I_2'],
                   ['-12', '-12'], at=[3.85, 1.5, 0])
        self.say('The second way is a hybrid. Use the shortcut, but only where there is no dependent supply.',
                 *m.empty())
        self.say('So mesh one is filled in as before.', LaggedStart(*m.row(0), lag_ratio=0.5))
        e = eq('V_{S1}', '-', '(', 'r:I_2', '-', 'b:I_1', ')', 'R_3', '-', 'r:I_2', 'R_4', '-', 'r:I_2', 'R_5',
               '+', '3', '(', '2', 'b:I_1', ')', '=', '0', size=31)
        e.shift(np.array([6.35, -0.4, 0]) - equals(e).get_center())
        self.say('Write out mesh two by hand, with two I one in place of V sub X.', Write(e), run_time=2)
        n = eq('10', 'b:I_1', '-', '16', 'r:I_2', '=', '-12', size=38)
        n.shift(np.array([4.6, -1.15, 0]) - equals(n).get_center())
        self.say('Group the terms, and copy the numbers into the second row.', Write(n),
                 LaggedStart(*m.row(1), lag_ratio=0.5), run_time=2.5)
        s = stack(eq('b:I_1', '=', 'b:-947.4' + MA, size=40), eq('r:I_2', '=', 'r:157.9' + MA, size=40),
                  top=-2.05, x=3.4, gap=0.75)
        self.say('The mesh currents are the same. The hybrid is a little slower, but easier to get right.',
                 Write(s[0]), Write(s[1]))
        self.finish()


class Strategy(BookScene):
    PLAN = ((0, '1. How many meshes?'),
            (0, '2. Any current supplies?'),
            (1, 'In one mesh: KCL instead of its KVL'),
            (1, 'Between two meshes: KCL, and KVL around the super-mesh'),
            (0, '3. Any dependent supplies?'),
            (0, '4. Write the equations'),
            (0, '5. Solve the system'),
            (0, '6. Find what you were asked for'),
            (1, 'A current: add up the mesh currents'),
            (1, "A resistor's voltage: its current, then Ohm's law"),
            (1, 'Any other voltage: KVL'))

    def construct(self):
        self.title('Strategy for Mesh Analysis')

        lines = VGroup()
        for i, (level, text) in enumerate(self.PLAN):
            line = Tex(text, font_size=32 if level else 40)
            start = np.array([-4.6 + 0.8*level, 2.5 - 0.53*i, 0])
            line.shift(start - line[0][0].get_corner(DL))
            lines.add(line)
        self.last = None

        def show(i):
            old, self.last = self.last, lines[i]
            color = COLORS['y']
            return [FadeIn(lines[i].set_color(color), shift=RIGHT*0.3)] + (
                [old.animate.set_color(WHITE)] if old else [])

        self.say('Before you write anything, look at the circuit and make a plan.')
        self.say('First, count the meshes. That is how many unknowns you have, '
                 'and how many equations you need.', *show(0))
        self.say('Second, look for current supplies. Each one gives you a K C L equation.', *show(1))
        self.say('If a supply is in just one mesh, skip the K V L for that mesh.', *show(2))
        self.say('If it is between two meshes, write the K V L around both of them: a super-mesh.', *show(3))
        self.say('Third, look for dependent supplies. Write what controls them using the mesh currents.',
                 *show(4))
        self.say('Fourth, write the equations. Be careful with the signs, and the order of the terms.',
                 *show(5))
        self.say('Fifth, solve the system, any way you like.', *show(6))
        self.say('Last, use the mesh currents to find what you were asked for.', *show(7))
        self.say('For a current, add up the mesh currents that touch the arrow, with their signs.', *show(8))
        self.say("For the voltage across a resistor, find its current, then use Ohm's law.", *show(9))
        self.say('For any other voltage, such as across a current supply, write a K V L equation '
                 'and solve for it.', *show(10))
        self.say('It is the same plan every time. That is what makes mesh analysis a method.',
                 lines[10].animate.set_color(WHITE))
        self.finish()
