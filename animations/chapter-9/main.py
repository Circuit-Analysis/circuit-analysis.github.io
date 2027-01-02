"""Animations for chapter 9, Superposition.

See ../book_scene.py for how to render them.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from book_scene import *  # noqa: E402
from circuit import *  # noqa: E402

V, OHM, A, MA, KOHM = r'~\text{V}', r'~\Omega', r'~\text{A}', r'~\text{mA}', r'~\text{k}\Omega'

# Each sub-problem keeps its color in every scene
PARTS = (BLUE_C, ORANGE, GREEN_C)


def part_name(name, number):
    """The name of a value in one sub-problem, such as I_O^{(1)}."""
    return f'{name}^{{({number})}}'


def put(equation, x, y):
    """Move an equation so that its equals sign is at a point."""
    return equation.shift(np.array([x, y, 0]) - equals(equation).get_center())


def sub_title(number, y=2.5):
    return Tex(f'Sub-problem {number}', font_size=38, color=PARTS[number - 1]).move_to([3.7, y, 0])


def sum_title():
    return Tex('Add the parts', font_size=38, color=COLORS['y']).move_to([3.7, 2.5, 0])


def swap(old, new):
    return [FadeOut(old), FadeIn(new)]


def relabel(arrow, number, side):
    """The label of a current arrow, or a voltage, for one sub-problem."""
    label = MathTex(part_name('I_O', number), font_size=32, color=PARTS[number - 1])
    return label.next_to(arrow.head, side, buff=0.12)


def result(name, number, value, x, y=-3.25):
    """The answer of a sub-problem, to keep under the circuit."""
    return put(MathTex(part_name(name, number), '=', value, font_size=38, color=PARTS[number - 1]), x, y)


def battery_circuit():
    """The first example: two batteries and three resistors."""
    x, x1, x2, y, top = -5.8, -3.1, -0.4, -2.1, 1.3
    small = dict(size=30, buff=0.14)
    c = VGroup()
    c.vs1 = battery([x, y], [x, top], 'V_{S1}', '30' + V, side=LEFT, **small)
    c.r1 = resistor([x, top], [x1, top], 'R_1', '10' + OHM, size=32)
    c.r2 = resistor([x1, top], [x1, y], 'R_2', '10' + OHM, side=LEFT, **small)
    c.r3 = resistor([x1, top], [x2, top], 'R_3', '10' + OHM, size=32)
    c.vs2 = battery([x2, y], [x2, top], 'V_{S2}', '60' + V, side=RIGHT, **small)
    c.io = current_arrow(c.r2, 'I_O', RIGHT, at=0.87, size=32)
    c.meshes = VGroup(mesh_current([x + 1.1, -0.4], 'I_1', GRAY_A, radius=0.4, size=32),
                      mesh_current([x1 + 1.35, -0.4], 'I_2', GRAY_A, radius=0.4, size=32))
    c.add(c.vs1, c.r1, c.r2, c.r3, c.vs2, wire([x, y], [x2, y]), ground([x, y]), c.io)
    return c


def current_supply_circuit():
    """The second example: a battery and a current supply."""
    x, x1, x2, y, top = -5.8, -3.1, -0.4, -2.1, 1.3
    small = dict(size=30, buff=0.14)
    c = VGroup()
    c.vs = battery([x, y], [x, top], 'V_S', '30' + V, side=LEFT, **small)
    c.r1 = resistor([x, top], [x1, top], 'R_1', '10' + OHM, size=32)
    c.r2 = resistor([x1, top], [x1, y], 'R_2', '10' + OHM, side=LEFT, **small)
    c.r3 = resistor([x1, top], [x2, top], 'R_3', '10' + OHM, size=32)
    c.cs = current_source([x2, top], [x2, y], 'I_S', '-3' + A, side=RIGHT, **small)
    c.signs = polarity(c.r2, RIGHT, distance=0.4)
    c.vo = MathTex('V_O', font_size=32).move_to(c.r2.middle + 0.5*RIGHT)
    c.meshes = VGroup(mesh_current([x + 1.1, -0.4], 'I_1', GRAY_A, radius=0.4, size=32),
                      mesh_current([x1 + 1.55, -0.4], 'I_2', GRAY_A, radius=0.4, size=32))
    c.add(c.vs, c.r1, c.r2, c.r3, c.cs, wire([x, y], [x2, y]), ground([x, y]), c.signs, c.vo)
    return c


def vo_part(c, number):
    return MathTex(part_name('V_O', number), font_size=32, color=PARTS[number - 1]).move_to(c.vo).shift(0.08*RIGHT)


def off_examples():
    """A voltage supply and a current supply, each with what it turns into."""
    vs = source([-4.6, -2.1], [-4.6, 0.9], 'V_S', side=LEFT)
    cs = current_source([1.6, -2.1], [1.6, 0.9], 'I_S', side=LEFT)
    return vs, cs


class SuperpositionTheorem(BookScene):
    def construct(self):
        self.title('Superposition')

        c = battery_circuit()
        whole = c.copy().scale(0.58).move_to([0, 1.5, 0])
        self.say('Superposition is the first circuit theorem in this book.', FadeIn(whole), run_time=1.5)
        self.say('This circuit has two independent supplies, and they both push current through R two.',
                 *[Indicate(whole[i], color=COLORS['y'], scale_factor=1.15) for i in (0, 4)], run_time=2)

        one, two = battery_circuit(), battery_circuit()
        for copy, number, off in ((one, 1, 'vs2'), (two, 2, 'vs1')):
            supply = getattr(copy, off)
            copy.remove(supply, copy.io)
            copy.add(shorted(supply, GRAY_B), VGroup(copy.io.head.copy().set_color(PARTS[number - 1]),
                                                     relabel(copy.io, number, RIGHT)))
            copy.scale(0.58).move_to([-3.4 if number == 1 else 3.4, -1.35, 0])
        equal, plus = MathTex('=', font_size=60).move_to([-6.4, -1.3, 0]), MathTex('+', font_size=60).move_to([0, -1.3, 0])
        self.say('The theorem says that we can look at the supplies one at a time.',
                 FadeIn(equal), TransformFromCopy(whole, one), run_time=2)
        self.say('Find the current caused by the first supply by itself, and the current caused by the second '
                 'by itself.', FadeIn(plus), TransformFromCopy(whole, two), run_time=2)
        total = MathTex('I_O', '=', part_name('I_O', 1), '+', part_name('I_O', 2), font_size=48).move_to([0, -3.4, 0])
        total[2].set_color(PARTS[0])
        total[4].set_color(PARTS[1])
        self.say('Then add them. The sum is the current with both supplies on. '
                 'It works for any voltage or current in the circuit.', Write(total), run_time=2)

        self.clear_all()
        vs, cs = off_examples()
        self.say('To see what one supply does by itself, switch off all the other independent supplies.',
                 FadeIn(vs), FadeIn(cs))
        arrows = VGroup(*[Arrow([x, -0.6, 0], [x + 1.3, -0.6, 0], color=GRAY_B, buff=0) for x in (-3.8, 2.4)])
        zero_v = MathTex('0' + V, font_size=40, color=COLORS['y']).next_to(arrows[0], UP)
        zero_a = MathTex('0' + A, font_size=40, color=COLORS['y']).next_to(arrows[1], UP)
        short = shorted(vs).shift(2.6*RIGHT)
        gap = opened(cs).shift(2.6*RIGHT)
        names = [Tex(text, font_size=36, color=COLORS['y']).next_to(m, DOWN, buff=0.3)
                 for text, m in (('Short circuit', short), ('Open circuit', gap))]
        self.say('A voltage supply that is off gives zero volts. So it turns into a plain wire, a short circuit.',
                 GrowArrow(arrows[0]), FadeIn(zero_v), FadeIn(short), FadeIn(names[0]), run_time=2)
        self.say('A current supply that is off gives zero amps. So it turns into a gap, an open circuit.',
                 GrowArrow(arrows[1]), FadeIn(zero_a), FadeIn(gap), FadeIn(names[1]), run_time=2)
        note = Tex('One circuit to solve for each independent supply', font_size=36).move_to([0, 2.1, 0])
        self.say('This is not a fast method, because there is one circuit to solve for each supply. '
                 'But for some circuits, it is the only way.', FadeIn(note))
        self.finish()


class TheSteps(BookScene):
    def construct(self):
        self.title('The Steps for Superposition')

        texts = ('Pick one independent supply.', 'Switch off the other supplies.',
                 'Solve for the value you want.', 'Repeat for the other supplies.',
                 'Add the results, with their signs.')
        rows = VGroup(*[Tex(f'{i}. {text}', font_size=34) for i, text in enumerate(texts, 1)])
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to([0, 0.3, 0]).to_edge(LEFT, buff=8.3)
        c = current_supply_circuit()
        self.say('There are five steps. We will use this circuit, and look for V sub O.', FadeIn(c))

        keep = SurroundingRectangle(VGroup(c.vs.body, c.vs.label), color=PARTS[0], buff=0.12)
        self.say('Step one. Pick one of the independent supplies. The order does not matter, '
                 'so start with the battery.', FadeIn(rows[0]), Create(keep))
        gap = opened(c.cs, GRAY_B)
        self.say('Step two. Switch off all the others. Voltage supplies turn into shorts, and current supplies '
                 'turn into opens.', FadeIn(rows[1]), *swap(c.cs, gap), run_time=2)
        first = vo_part(c, 1)
        self.say('Step three. Solve for the value that you want, using any method you like.',
                 FadeIn(rows[2]), *swap(c.vo, first))
        self.say('Keep the plus and minus signs, or the arrow, just as they are in the original circuit. '
                 'If you turn them around, the results will not add up.',
                 Indicate(c.signs, color=COLORS['y'], scale_factor=1.4), run_time=2)
        short, other = shorted(c.vs, GRAY_B), vo_part(c, 2)
        box_2 = SurroundingRectangle(VGroup(c.cs.body, c.cs.label), color=PARTS[1], buff=0.12)
        self.say('Step four. Do it again for the next supply. Put the current supply back, and switch off the '
                 'battery.', FadeIn(rows[3]), FadeOut(keep), *swap(gap, c.cs), *swap(c.vs, short),
                 *swap(first, other), Create(box_2), run_time=2)
        total = MathTex('V_O', '=', part_name('V_O', 1), '+', part_name('V_O', 2), font_size=44)
        total[2].set_color(PARTS[0])
        total[4].set_color(PARTS[1])
        total.move_to([3.6, -2.9, 0])
        self.say('Step five. Add the results. Some of them may be negative, so be careful with the signs.',
                 FadeIn(rows[4]), FadeOut(box_2), *swap(short, c.vs), *swap(other, c.vo), Write(total), run_time=2)
        self.finish()


def mesh_system(labels, rows, constants, y=1.2):
    return System(labels, rows, ['I_1', 'I_2'], constants, at=[3.55, y, 0], size=36)


class TwoVoltageSupplies(BookScene):
    def construct(self):
        self.title('Two Voltage Supplies')

        c = battery_circuit()
        self.say('Find I sub O, the current down through R two. There are two independent supplies, '
                 'so there are two sub-problems.', FadeIn(c), run_time=2)

        head, short, label = sub_title(1), shorted(c.vs2, GRAY_B), relabel(c.io, 1, RIGHT)
        self.say('Sub-problem one. Keep V S one, and replace V S two with a short.',
                 FadeIn(head), *swap(c.vs2, short))
        self.say('The small one means that this is only the part of I sub O that comes from the first supply.',
                 *swap(c.io.label, label), c.io.head.animate.set_color(PARTS[0]))
        labels = ['KVL $I_1$', 'KVL $I_2$']
        m = mesh_system(labels, [['20', '-10'], ['-10', '20']], ['30', '0'])
        self.say('We can use any method to solve it. Here is the mesh shortcut.', FadeIn(c.meshes), *m.empty())
        self.say('Mesh one has R one and R two, so enter twenty. It shares R two, so enter minus ten. '
                 'The battery is a rise of thirty volts.', LaggedStart(*m.row(0), lag_ratio=0.5), run_time=3)
        self.say('Mesh two also has twenty ohms, and shares the same ten. It has no supply now, so enter zero.',
                 LaggedStart(*m.row(1), lag_ratio=0.5), run_time=3)
        found = MathTex('I_1', '=', '2' + A, r'\qquad', 'I_2', '=', '1' + A, font_size=38).move_to([3.7, -0.2, 0])
        self.say('I one is two amps, and I two is one amp.', Write(found))
        answer = MathTex(part_name('I_O', 1), '=', 'I_1', '-', 'I_2', '=', '2', '-', '1', '=', '1' + A, font_size=38)
        answer.move_to([3.7, -1.1, 0])
        answer[0].set_color(PARTS[0])
        answer[-1].set_color(PARTS[0])
        kept = result('I_O', 1, '1' + A, -5.0)
        self.say('I one goes down through R two, and I two goes up. So the first part is two minus one: one amp.',
                 Write(answer), run_time=2)
        self.play(TransformFromCopy(VGroup(answer[0], answer[-1]), kept), run_time=0.8)

        head_2, short_2, label_2 = sub_title(2), shorted(c.vs1, GRAY_B), relabel(c.io, 2, RIGHT)
        self.say('Sub-problem two. Put V S two back, and replace V S one with a short.',
                 *swap(head, head_2), *swap(short, c.vs2), *swap(c.vs1, short_2), *swap(label, label_2),
                 c.io.head.animate.set_color(PARTS[1]), FadeOut(found), FadeOut(answer), FadeOut(m.b.get_entries()),
                 run_time=2)
        m2 = mesh_system(labels, [['20', '-10'], ['-10', '20']], ['0', '-60'])
        m2.shift(m.a.get_center() - m2.a.get_center())
        self.say('The resistors are the same, so the matrix is the same. Only the right side changes.',
                 Indicate(m.a.get_entries(), color=COLORS['y'], scale_factor=1.1))
        self.say('Mesh one has no supply now. Going clockwise around mesh two, V S two is a drop of sixty volts.',
                 FadeOut(m.b.get_brackets()), FadeIn(m2.b.get_brackets()),
                 LaggedStart(m2.right(0), m2.right(1), lag_ratio=0.5), run_time=2)
        found_2 = MathTex('I_1', '=', '-2' + A, r'\qquad', 'I_2', '=', '-4' + A, font_size=38).move_to([3.7, -0.2, 0])
        self.say('I one is minus two amps, and I two is minus four.', Write(found_2))
        answer_2 = MathTex(part_name('I_O', 2), '=', 'I_1', '-', 'I_2', '=', '-2', '-', '(-4)', '=', '2' + A,
                           font_size=38).move_to([3.7, -1.1, 0])
        answer_2[0].set_color(PARTS[1])
        answer_2[-1].set_color(PARTS[1])
        kept_2 = result('I_O', 2, '2' + A, -1.9)
        self.say('The second part is minus two, minus negative four. That is two amps.', Write(answer_2), run_time=2)
        self.play(TransformFromCopy(VGroup(answer_2[0], answer_2[-1]), kept_2), run_time=0.8)

        total = MathTex('I_O', '=', '1' + A, '+', '2' + A, '=', '3' + A, font_size=46).move_to([3.7, -2.4, 0])
        total[2].set_color(PARTS[0])
        total[4].set_color(PARTS[1])
        total[-1].set_color(COLORS['y'])
        c.io.label.set_color(COLORS['y'])
        self.say('Now switch everything back on, and add the two parts. I sub O is three amps.',
                 *swap(head_2, sum_title()), *swap(short_2, c.vs1), *swap(label_2, c.io.label), c.io.head.animate.set_color(COLORS['y']),
                 Write(total), run_time=2)
        check = Tex(r'Both on: $I_1 = 0$, $I_2 = -3~\text{A}$, so $I_O = 3~\text{A}$', font_size=32,
                    color=GRAY_A).move_to([3.7, -3.25, 0])
        self.say('You can check it. Mesh analysis of the whole circuit gives zero and minus three amps, '
                 'so I sub O is three amps again.', FadeIn(check))
        self.finish()


class CurrentSupply(BookScene):
    def construct(self):
        self.title('Superposition with a Current Supply')

        c = current_supply_circuit()
        self.say('This time one of the supplies is a current supply, and we want V sub O, the voltage across R two.',
                 FadeIn(c), run_time=2)
        self.say('I S is minus three amps, pointing down. So three amps really flow up through it.',
                 Indicate(c.cs, color=COLORS['y'], scale_factor=1.15))

        head, gap, label = sub_title(1), opened(c.cs, GRAY_B), vo_part(c, 1)
        self.say('Sub-problem one. Keep the battery, and replace the current supply with an open.',
                 FadeIn(head), *swap(c.cs, gap), *swap(c.vo, label), run_time=2)
        c.r3.save_state()
        self.say('No current can flow through R three now. That leaves one mesh, with R one and R two in series.',
                 c.r3.animate.fade(0.65), FadeIn(c.meshes[0]))
        first = MathTex('I_1', '=', r'{30~\text{V} \over 20~\Omega}', '=', '1.5' + A, font_size=40).move_to([3.7, 1.3, 0])
        self.say('The current is thirty volts over twenty ohms: one and a half amps.', Write(first))
        answer = MathTex(part_name('V_O', 1), '=', 'I_1', 'R_2', '=', '1.5', r'\cdot', '10', '=', '15' + V, font_size=40)
        answer.move_to([3.7, 0.1, 0])
        answer[0].set_color(PARTS[0])
        answer[-1].set_color(PARTS[0])
        kept = result('V_O', 1, '15' + V, -5.0)
        self.say('Multiply by R two, and the first part of V sub O is fifteen volts.', Write(answer))
        self.play(TransformFromCopy(VGroup(answer[0], answer[-1]), kept), run_time=0.8)

        head_2, short, label_2 = sub_title(2), shorted(c.vs, GRAY_B), vo_part(c, 2)
        self.say('Sub-problem two. Put the current supply back, and replace the battery with a short.',
                 *swap(head, head_2), *swap(gap, c.cs), *swap(c.vs, short), *swap(label, label_2),
                 Restore(c.r3), FadeOut(first), FadeOut(answer), run_time=2)
        m = mesh_system(['KVL $I_1$', 'KCL $I_S$'], [['20', '-10'], ['0', '1']], ['0', '-3'])
        self.say('Now there are two meshes.', FadeIn(c.meshes[1]), *m.empty())
        self.say('Mesh one has twenty ohms, shares ten, and has no supply.',
                 LaggedStart(*m.row(0), lag_ratio=0.5), run_time=2.5)
        self.say('Mesh two runs through the current supply. So I two is simply minus three amps.',
                 LaggedStart(*m.row(1), lag_ratio=0.5), run_time=2.5)
        found = MathTex('I_1', '=', '-1.5' + A, r'\qquad', 'I_2', '=', '-3' + A, font_size=38).move_to([3.7, -0.2, 0])
        self.say('That makes I one minus one and a half amps.', Write(found))
        answer_2 = MathTex(part_name('V_O', 2), '=', '(I_1 - I_2)', 'R_2', '=', r'1.5 \cdot 10', '=', '15' + V,
                           font_size=36).move_to([3.95, -1.1, 0])
        answer_2[0].set_color(PARTS[1])
        answer_2[-1].set_color(PARTS[1])
        kept_2 = result('V_O', 2, '15' + V, -1.9)
        self.say('The current down through R two is I one minus I two, which is one and a half amps. '
                 'So the second part is also fifteen volts.', Write(answer_2), run_time=2)
        self.play(TransformFromCopy(VGroup(answer_2[0], answer_2[-1]), kept_2), run_time=0.8)

        total = MathTex('V_O', '=', '15' + V, '+', '15' + V, '=', '30' + V, font_size=46).move_to([3.7, -2.5, 0])
        total[2].set_color(PARTS[0])
        total[4].set_color(PARTS[1])
        total[-1].set_color(COLORS['y'])
        c.vo.set_color(COLORS['y'])
        self.say('Add the two parts, and V sub O is thirty volts.', *swap(head_2, sum_title()), *swap(short, c.vs), *swap(label_2, c.vo),
                 Write(total), run_time=2)
        self.finish()


def three_supply_circuit():
    """The third example, with a second loop on top."""
    x, x1, x2, y, mid, top = -5.7, -3.2, -0.7, -2.3, 0.0, 1.9
    small = dict(size=28, buff=0.12)
    c = VGroup()
    c.vs1 = battery([x, y], [x, mid], 'V_{S1}', '12' + V, side=LEFT, **small)
    c.r1 = resistor([x, mid], [x1, mid], 'R_1', '4' + KOHM, **small)
    c.r2 = resistor([x1, mid], [x1, y], 'R_2', '4' + KOHM, side=LEFT, **small)
    c.cs = current_source([x1, mid], [x2, mid], 'I_S', '6' + MA, side=UP, **small)
    c.r3 = resistor([x2, mid], [x2, y], 'R_3', '4' + KOHM, side=RIGHT, **small)
    c.r4 = resistor([x, top], [x1, top], 'R_4', '4' + KOHM, **small)
    c.vs2 = source([x2, top], [x1, top], 'V_{S2}', '12' + V, side=UP, **small)
    c.io = current_arrow(c.r1, 'I_O', DOWN, at=0.84, size=30)
    c.add(c.vs1, c.r1, c.r2, c.cs, c.r3, c.r4, c.vs2, wire([x, mid], [x, top]), wire([x2, top], [x2, mid]),
          wire([x, y], [x2, y]), ground([x, y]), c.io)
    c.left, c.middle, c.right = [x, mid, 0], [x1, mid, 0], [x2, mid, 0]
    c.corners = x, x1, x2, y, mid, top
    return c


class ThreeSupplies(BookScene):
    def construct(self):
        self.title('Three Supplies')

        c = three_supply_circuit()
        x, x1, x2, y, mid, top = c.corners
        self.say('This circuit has three independent supplies. So there are three sub-problems, '
                 'and each one gives us a part of I sub O.', FadeIn(c), run_time=2)
        self.say('You could use mesh analysis for all of them. But it is worth looking at each circuit first, '
                 'because switching off supplies can make it very simple.')

        # V_S1 by itself
        head, gap, short = sub_title(1), opened(c.cs, GRAY_B), shorted(c.vs2, GRAY_B)
        label = relabel(c.io, 1, DOWN)
        self.say('Sub-problem one. Keep V S one. The current supply turns into an open, and V S two turns into a short.',
                 FadeIn(head), *swap(c.cs, gap), *swap(c.vs2, short), *swap(c.io.label, label),
                 c.io.head.animate.set_color(PARTS[0]), run_time=2)
        path = loop_path([x + 0.45, y + 0.3], [x + 0.45, mid - 0.75], [x1 - 1.05, mid - 0.75], [x1 - 1.05, y + 0.3],
                         color=PARTS[0])
        self.say('Because of the gap, the current in R one can only go down through R two. '
                 'They are in series, across twelve volts.', Create(path), run_time=2)
        answer = MathTex(part_name('I_O', 1), '=', r'{12~\text{V} \over 8~\text{k}\Omega}', '=', '1.5' + MA, font_size=42)
        answer.move_to([3.9, 1.0, 0])
        answer[0].set_color(PARTS[0])
        answer[-1].set_color(PARTS[0])
        kept = result('I_O', 1, '1.5' + MA, 3.5, -0.9)
        self.say('Twelve volts over eight k is one and a half milliamps.', Write(answer))
        self.play(TransformFromCopy(VGroup(answer[0], answer[-1]), kept), run_time=0.8)

        # V_S2 by itself
        head_2, short_1, label_2 = sub_title(2), shorted(c.vs1, GRAY_B), relabel(c.io, 2, DOWN)
        self.say('Sub-problem two. V S two comes back, and V S one turns into a short.',
                 *swap(head, head_2), *swap(short, c.vs2), *swap(c.vs1, short_1), *swap(label, label_2),
                 c.io.head.animate.set_color(PARTS[1]), FadeOut(path), FadeOut(answer), run_time=2)
        ends = VGroup(wire([x1, y], [x, y], [x, mid], color=COLORS['y']).set_stroke(width=8))
        self.say('Now look at R one and R two. The short connects both of their ends to ground.', Create(ends),
                 Indicate(c.r1.body, color=COLORS['y']), Indicate(c.r2.body, color=COLORS['y']), run_time=2)
        answer_2 = MathTex(part_name('I_O', 2), '=', '0' + A, font_size=42, color=PARTS[1]).move_to([3.9, 1.0, 0])
        kept_2 = result('I_O', 2, '0' + A, 3.5, -1.6)
        self.say('With no voltage across them, no current flows. This part is zero. '
                 'The current from V S two goes around through R three instead.', Write(answer_2))
        self.play(TransformFromCopy(answer_2, kept_2), run_time=0.8)

        # I_S by itself
        head_3, short_2, label_3 = sub_title(3), shorted(c.vs2, GRAY_B), relabel(c.io, 3, DOWN)
        self.say('Sub-problem three. Now keep only the current supply. Both voltage supplies are shorts.',
                 *swap(head_2, head_3), *swap(c.vs2, short_2), *swap(gap, c.cs), *swap(label_2, label_3),
                 c.io.head.animate.set_color(PARTS[2]), FadeOut(answer_2), run_time=2)
        dot = Dot(c.middle, color=COLORS['y'], radius=0.11)
        self.say('The supply pulls six milliamps out of this node. That current comes from ground, '
                 'through R one and through R two.', FadeIn(dot, scale=2),
                 Indicate(c.cs.body, color=COLORS['y'], scale_factor=1.3), run_time=2)
        answer_3 = MathTex(part_name('I_O', 3), '=', r'{6~\text{mA} \over 2}', '=', '3' + MA, font_size=42)
        answer_3.move_to([3.9, 1.0, 0])
        answer_3[0].set_color(PARTS[2])
        answer_3[-1].set_color(PARTS[2])
        kept_3 = result('I_O', 3, '3' + MA, 3.5, -2.3)
        self.say('The two resistors are equal, and they are in parallel. So each one carries half: three milliamps.',
                 Write(answer_3), run_time=2)
        self.play(TransformFromCopy(VGroup(answer_3[0], answer_3[-1]), kept_3), run_time=0.8)

        line = Line([2.4, -2.65, 0], [5.3, -2.65, 0], stroke_width=2, color=GRAY_B)
        total = put(MathTex('I_O', '=', '4.5' + MA, font_size=42, color=COLORS['y']), 3.5, -3.1)
        c.io.label.set_color(COLORS['y'])
        self.say('Add all three. I sub O is four and a half milliamps.', *swap(head_3, sum_title()), *swap(short_1, c.vs1), *swap(short_2, c.vs2),
                 *swap(label_3, c.io.label), c.io.head.animate.set_color(COLORS['y']), FadeOut(ends), FadeOut(dot),
                 Create(line), Write(total), run_time=2)
        self.finish()


def dependent_circuit():
    """The last example, with a dependent voltage supply."""
    x, x1, x2, y, top = -5.7, -3.1, -0.5, -2.1, 1.3
    small = dict(size=30, buff=0.14)
    c = VGroup()
    c.vs1 = source([x, y], [x, top], 'V_{S1}', '2I_O', side=LEFT, dependent=True, **small)
    c.r1 = resistor([x, top], [x1, top], 'R_1', '12' + OHM, size=32)
    c.cs = current_source([x1, y], [x1, top], 'I_S', '2' + A, side=RIGHT, **small)
    c.r2 = resistor([x1, top], [x2, top], 'R_2', '6' + OHM, size=32)
    c.vs2 = battery([x2, y], [x2, top], 'V_{S2}', '12' + V, side=RIGHT, **small)
    c.io = current_arrow(c.r2, 'I_O', DOWN, reverse=True, at=0.15, size=32)
    c.add(c.vs1, c.r1, c.cs, c.r2, c.vs2, wire([x, y], [x2, y]), ground([x, y]), c.io)
    c.meshes = VGroup(mesh_current([x + 1.35, -0.4], 'I_1', GRAY_A, radius=0.38, size=32),
                      mesh_current([x1 + 1.85, -0.4], 'I_2', GRAY_A, radius=0.38, size=32))
    c.single = mesh_current([x1, -0.5], 'I', GRAY_A, radius=0.55, size=36)
    c.single.label.shift(0.33*LEFT)
    return c


class DependentSupplies(BookScene):
    def construct(self):
        self.title('Superposition with Dependent Supplies')

        c = dependent_circuit()
        self.say('This circuit has three supplies. So how many sub-problems are there?', FadeIn(c), run_time=2)
        self.say('Not three. Only two. The diamond is a dependent supply, and we only count the independent ones.',
                 Indicate(c.vs1.body, color=COLORS['y'], scale_factor=1.3), run_time=2)
        rule = Tex('Never switch off a dependent supply', font_size=36, color=COLORS['y']).move_to([3.8, 0.9, 0])
        self.say('A dependent supply does not work by itself. It follows I sub O. '
                 'So it stays in the circuit in every sub-problem.', FadeIn(rule),
                 Indicate(c.io, color=COLORS['y'], scale_factor=1.3), run_time=2)

        # I_S by itself
        def value(number):
            new = MathTex('2' + part_name('I_O', number), font_size=28, color=PARTS[number - 1])
            return new.move_to(c.vs1.label[1]).align_to(c.vs1.label[1], RIGHT)

        head, short, label, twice = sub_title(1), shorted(c.vs2, GRAY_B), relabel(c.io, 1, DOWN), value(1)
        self.say('Sub-problem one. Keep the current supply, and replace the battery with a short.',
                 FadeOut(rule), FadeIn(head), *swap(c.vs2, short), *swap(c.io.label, label),
                 c.io.head.animate.set_color(PARTS[0]), run_time=2)
        self.say('The diamond now gives two times the I sub O of this sub-problem.', *swap(c.vs1.label[1], twice))
        one = part_name('I_O', 1)
        e = [MathTex('2' + one, '-', '12', 'I_1', '-', '6', 'I_2', '=', '0', font_size=38),
             MathTex('I_2', '-', 'I_1', '=', '2' + A, font_size=38),
             MathTex(one, '=', '-', 'I_2', font_size=38)]
        for row, height in zip(e, (1.65, 0.95, 0.25)):
            put(row, 4.9, height)
        e[0][0][1:].set_color(PARTS[0])
        e[2][0].set_color(PARTS[0])
        self.say('The current supply is shared by two meshes. So write a K V L around the outside,',
                 FadeIn(c.meshes), Write(e[0]), run_time=2)
        self.say('and a K C L for the supply.', Write(e[1]))
        self.say('I two flows to the right through R two, and I sub O flows to the left. So I sub O is minus I two.',
                 Write(e[2]), Indicate(c.io.head, color=COLORS['y'], scale_factor=1.5), run_time=2)
        found = MathTex('I_1', '=', '-0.8' + A, r'\qquad', 'I_2', '=', '1.2' + A, font_size=38).move_to([3.7, -0.65, 0])
        self.say('Solve those. I one is minus zero point eight amps, and I two is one point two.', Write(found))
        answer = put(MathTex(one, '=', '-1.2' + A, font_size=42, color=PARTS[0]), 3.6, -1.5)
        kept = result('I_O', 1, '-1.2' + A, -5.0)
        self.say('So the first part is minus one point two amps.', Write(answer))
        self.play(TransformFromCopy(answer, kept), run_time=0.8)

        # V_S2 by itself
        head_2, gap, label_2, twice_2 = sub_title(2), opened(c.cs, GRAY_B), relabel(c.io, 2, DOWN), value(2)
        self.say('Sub-problem two. The battery comes back, and the current supply turns into an open. '
                 'The diamond stays.', *swap(head, head_2), *swap(short, c.vs2), *swap(c.cs, gap),
                 *swap(label, label_2), *swap(twice, twice_2), c.io.head.animate.set_color(PARTS[1]),
                 FadeOut(c.meshes), *[FadeOut(row) for row in e], FadeOut(found), FadeOut(answer), run_time=2)
        two = part_name('I_O', 2)
        f = [MathTex('2' + two, '-', '12', 'I', '-', '6', 'I', '-', '12', '=', '0', font_size=38),
             MathTex(two, '=', '-', 'I', font_size=38), MathTex('-', '20', 'I', '=', '12', font_size=38),
             MathTex('I', '=', '-0.6' + A, font_size=38)]
        for row, height in zip(f, (1.65, 0.95, 0.25, -0.45)):
            put(row, 4.9, height)
        f[0][0][1:].set_color(PARTS[1])
        f[1][0].set_color(PARTS[1])
        self.say('There is only one mesh. Going clockwise, the diamond is a rise. The two resistors and the battery '
                 'are drops.', FadeIn(c.single), Write(f[0]), run_time=2.5)
        self.say('The long line on a battery is its plus side. So we go from plus to minus, and that is minus twelve.',
                 Indicate(c.vs2.body, color=COLORS['y'], scale_factor=1.3),
                 Indicate(VGroup(f[0][7], f[0][8]), color=COLORS['y'], scale_factor=1.3), run_time=2)
        self.say('Again, I sub O is minus the mesh current.', Write(f[1]))
        self.say('Put that in. Minus twenty I is twelve, so I is minus zero point six amps.', Write(f[2]), Write(f[3]),
                 run_time=2)
        answer_2 = put(MathTex(two, '=', '0.6' + A, font_size=42, color=PARTS[1]), 3.6, -1.5)
        kept_2 = result('I_O', 2, '0.6' + A, -1.7)
        self.say('The second part is positive: zero point six amps.', Write(answer_2))
        self.play(TransformFromCopy(answer_2, kept_2), run_time=0.8)

        total = MathTex('I_O', '=', '-1.2' + A, '+', '0.6' + A, '=', '-0.6' + A, font_size=44).move_to([3.7, -2.6, 0])
        total[2].set_color(PARTS[0])
        total[4].set_color(PARTS[1])
        total[-1].set_color(COLORS['y'])
        c.io.label.set_color(COLORS['y'])
        self.say('The two parts have opposite signs, so they partly cancel. I sub O is minus zero point six amps.',
                 *swap(head_2, sum_title()), *swap(gap, c.cs), *swap(label_2, c.io.label), *swap(twice_2, c.vs1.label[1]), FadeOut(c.single),
                 c.io.head.animate.set_color(COLORS['y']), Write(total), run_time=2)
        self.say('The minus sign means that the current really flows to the right, into the battery.',
                 Indicate(c.io, color=COLORS['y'], scale_factor=1.4))
        self.finish()
