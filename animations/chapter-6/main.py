"""Animations for chapter 6, Review of Solving Linear Systems.

One scene for each section. See ../book_scene.py for how to render them.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from book_scene import *  # noqa: E402

INTRODUCTION = Path(__file__).resolve().parents[1] / 'introduction'


def shelf_equations():
    """The three-shelf problem as it is first written down."""
    return (eq('g:x', '+', 'g:y', '+', 'g:z', '=', 'b:15'),
            eq('g:y', '=', 'g:x', 'b:-', 'b:1'),
            eq('g:z', '=', 'g:3x', 'b:-', 'b:1'))


def shelf_rows(size=48):
    """The three-shelf problem with unknowns on the left, constants on the right."""
    return (grid_eq('g:x', '+', 'g:y', '+', 'g:z', '=', 'b:15', size=size),
            grid_eq('g:-x', '+', 'g:y', '', '', '=', 'b:-1', size=size),
            grid_eq('g:-3x', '', '', '+', 'g:z', '=', 'b:-1', size=size))


class WhatIsALinearSystem(BookScene):
    def construct(self):
        self.title('What is a linear system?')

        rows = [grid_eq('g:x', '+', 'g:y', '+', 'g:z', '=', 'b:1', size=60),
                grid_eq('g:2x', '+', 'g:3y', '+', 'g:4z', '=', 'b:2', size=60),
                grid_eq('g:6x', '+', 'g:7y', '+', 'g:8z', '=', 'b:3', size=60)]
        stack(*rows, top=1.7, x=1.3, gap=1.05)
        for row in rows:
            row.set_color(WHITE)
        self.say('A linear system is a set of equations that all have to be true at once.',
                 LaggedStart(*[Write(r) for r in rows], lag_ratio=0.4), run_time=3)

        unknowns = VGroup(*[row[i][-1] for row in rows for i in (0, 2, 4)])
        constants = VGroup(*[row[6] for row in rows])
        coefficients = VGroup(*[row[i][:-1] for row in rows[1:] for i in (0, 2, 4)])

        labels = VGroup(Tex('3 unknowns', color=COLORS['g']),
                        Tex('3 constants', color=COLORS['b']),
                        Tex('9 coefficients', color=COLORS['y']))
        labels.arrange(RIGHT, buff=1.2).to_edge(DOWN, buff=1.2)

        self.say('The things we want to find are the unknowns. Here they are x, y and z.',
                 unknowns.animate.set_color(COLORS['g']), FadeIn(labels[0], shift=UP*0.3))
        self.say('Each equation has a constant: a plain number with no unknown attached.',
                 constants.animate.set_color(COLORS['b']), FadeIn(labels[1], shift=UP*0.3))
        self.say('The numbers that multiply the unknowns are the coefficients.',
                 coefficients.animate.set_color(COLORS['y']), FadeIn(labels[2], shift=UP*0.3))

        self.say('That looks like six coefficients. Where are the other three?',
                 Indicate(rows[0], color=COLORS['y'], scale_factor=1.08))
        full = grid_eq('g:1x', '+', 'g:1y', '+', 'g:1z', '=', 'b:1', size=60)
        full.shift(equals(rows[0]).get_center() - equals(full).get_center())
        for i in (0, 2, 4):
            full[i][0].set_color(COLORS['y'])
        self.say('They are in the first equation. An x on its own is really one times x.',
                 *[ReplacementTransform(rows[0][i], full[i]) for i in range(7)])
        self.say('Three unknowns, three equations, and nine coefficients.',
                 *[Circumscribe(label, color=label.get_color()) for label in labels],
                 run_time=2)
        self.finish()


class WhyAreWeInterested(BookScene):
    FOOT = 0.8      # Width of one foot of lumber on the screen

    def board(self, feet):
        return Rectangle(width=feet*self.FOOT, height=0.7, stroke_color=GOLD_A, stroke_width=2,
                         fill_color='#4A2F14', fill_opacity=1)

    def construct(self):
        self.title('Why are we interested?')

        mesh = SVGMobject(str(INTRODUCTION / 'mesh.svg')).set_color(WHITE)
        nodal = SVGMobject(str(INTRODUCTION / 'nodal.svg')).set_color(WHITE)
        mesh.scale_to_fit_height(3.8).move_to([-3.4, 0.2, 0])
        nodal.scale_to_fit_width(4.6).move_to([3.4, 0.2, 0])
        names = VGroup(Text('Mesh Analysis', font_size=32).next_to(mesh, DOWN, buff=0.4),
                       Text('Nodal Analysis', font_size=32))
        names[1].move_to([3.4, names[0].get_y(), 0])
        self.say('Linear systems turn up whenever we use mesh analysis or nodal analysis '
                 'on a circuit.', FadeIn(mesh), FadeIn(nodal), FadeIn(names))
        self.say('But they solve plenty of everyday problems too.')
        self.clear_all()

        whole = self.board(15).move_to([0, 1.5, 0])
        length = BraceLabel(whole, r'\text{15 feet}', brace_direction=UP, font_size=40)
        self.say('You have fifteen feet of lumber to make three shelves.',
                 GrowFromEdge(whole, LEFT), FadeIn(length))
        equal = VGroup(*[self.board(5) for _ in range(3)]).arrange(RIGHT, buff=0).move_to(whole)
        self.add(equal)
        self.remove(whole)
        spread = equal.copy().arrange(RIGHT, buff=0.25).move_to(whole)
        x_labels = VGroup(*[eq('g:x').move_to(b) for b in spread])
        self.say('If the shelves are all the same length, call that length x.',
                 Transform(equal, spread), FadeIn(x_labels))
        one = eq('3', 'g:x', '=', 'b:15').move_to([0, 0, 0])
        self.say('Three x equals fifteen.', Write(one))
        answer = eq('g:x', '=', 'b:15', '/', '3', '=', 'r:5').move_to([0, -1, 0])
        fives = VGroup(*[Tex('5 ft', color=COLORS['r'], font_size=44).move_to(b) for b in spread])
        self.say('So each shelf is five feet long. That one is easy.',
                 Write(answer), ReplacementTransform(x_labels, fives))
        self.play(FadeOut(one, answer, fives), run_time=0.7)

        unequal = VGroup(*[self.board(f) for f in (3.4, 2.4, 9.2)])
        unequal.arrange(RIGHT, buff=0.25).move_to(whole)
        names = VGroup(*[eq('g:' + n).move_to(b) for n, b in zip('xyz', unequal)])
        self.say('Now suppose the shelves have to be different lengths: x, y and z.',
                 Transform(equal, unequal), FadeIn(names))

        words = VGroup(*[Tex(t, font_size=38) for t in
                         ('All the lumber is used:', 'Second is 1 foot shorter than the first:',
                          'Third is 1 foot shorter than 3 times the first:')])
        equations = shelf_equations()
        for i, (w, e) in enumerate(zip(words, equations)):
            w.move_to([0, 0 - i*0.95, 0]).to_edge(LEFT, buff=0.7)
            e.move_to(w).to_edge(LEFT, buff=9)
        lines = ('Together they still use all fifteen feet.',
                 'The second shelf is one foot shorter than the first.',
                 'The third is one foot shorter than three times the first.')
        for line, w, e in zip(lines, words, equations):
            self.say(line, FadeIn(w, shift=RIGHT*0.3), Write(e))

        box = SurroundingRectangle(VGroup(*equations), color=COLORS['y'], buff=0.25)
        self.say('Now we have three unknowns and three equations: a linear system.', Create(box))
        self.say('Next, we will solve it.')
        self.finish()


class Substitution(BookScene):
    def construct(self):
        self.title('Solving by Substitution')

        e1, e2, e3 = shelf_equations()
        stack(e1, e2, e3, top=2.3, x=-3, gap=0.9)
        self.say('Here are the equations for our three shelves.',
                 LaggedStart(Write(e1), Write(e2), Write(e3), lag_ratio=0.3), run_time=2)
        self.say('The second and third equations already have y and z on their own.',
                 Indicate(e2[0], color=COLORS['y'], scale_factor=1.6),
                 Indicate(e3[0], color=COLORS['y'], scale_factor=1.6))
        self.say('So wherever we see y or z, we can put the right-hand side in its place.')

        s1 = eq('g:x', '+', '(', 'g:x', 'b:-', 'b:1', ')', '+', '(', 'g:3x', 'b:-', 'b:1', ')',
                '=', 'b:15')
        s2 = eq('(', '1', '+', '1', '+', '3', ')', 'g:x', '=', 'b:15', '+', 'b:1', '+', 'b:1')
        s3 = eq('5', 'g:x', '=', 'b:17')
        s4 = eq('g:x', '=', 'r:17/5', '=', 'r:3.4')
        stack(s1, s2, s3, s4, top=-0.6, x=1.6, gap=0.85)

        self.play(TransformFromCopy(e1[0], s1[0]), FadeIn(s1[1]),
                  TransformFromCopy(e1[5:], s1[13:]), run_time=1)
        self.say('Replace y with x minus one.',
                 TransformFromCopy(e2[2:], s1[3:6]), FadeIn(s1[2], s1[6], s1[7]))
        self.say('And replace z with three x minus one.',
                 TransformFromCopy(e3[2:], s1[9:12]), FadeIn(s1[8], s1[12]))
        self.say('Now there is only one unknown left.',
                 *[Indicate(s1[i][-1], color=COLORS['y'], scale_factor=1.5) for i in (0, 3, 9)])
        self.say('Collect the x terms on the left, and the constants on the right.', Write(s2))
        self.say('Five x equals seventeen.', Write(s3))
        self.say('So x is three point four.', Write(s4))

        answer_x = eq('g:x', '=', 'r:3.4').move_to([3.4, 2.3, 0])
        self.play(FadeOut(s1, s2, s3), ReplacementTransform(s4, answer_x), run_time=1)

        y1 = eq('g:y', '=', 'r:3.4', 'b:-', 'b:1', '=', 'r:2.4')
        z1 = eq('g:z', '=', '3', r'\times', 'r:3.4', 'b:-', 'b:1', '=', 'r:9.2')
        stack(y1, z1, top=-0.6, x=-3, gap=0.9)
        self.say('Put that back into the second equation, and y is two point four.',
                 TransformFromCopy(answer_x[2], y1[2]), Write(VGroup(*y1[:2], *y1[3:])))
        self.say('Put it into the third, and z is nine point two.',
                 TransformFromCopy(answer_x[2], z1[4]), Write(VGroup(*z1[:4], *z1[5:])))

        check = eq('r:3.4', '+', 'r:2.4', '+', 'r:9.2', '=', 'b:15').move_to([0, -2.7, 0])
        tick = Text('✓', color=COLORS['g'], font_size=48).next_to(check, RIGHT, buff=0.4)
        self.say('Finally, check the first equation. The three lengths add up to fifteen.',
                 Write(check), FadeIn(tick))
        self.finish()


class Elimination(BookScene):
    def tag(self, name, row):
        return Tex(f'({name})', font_size=36, color=GRAY_B).move_to([5.6, row.get_y(), 0])

    def construct(self):
        self.title('Solving by Elimination')

        before = shelf_equations()
        stack(*before, top=2.2, x=-0.5, gap=0.95)
        self.say('Let us solve the same three shelves a different way.',
                 LaggedStart(*[Write(e) for e in before], lag_ratio=0.3))
        rows = shelf_rows()
        stack(*rows, top=2.3, x=1.5, gap=0.75)
        names = VGroup(*[self.tag(f'A{i+1}', r) for i, r in enumerate(rows)])
        self.say('First, put every unknown on the left and every constant on the right.',
                 *[ReplacementTransform(b, r) for b, r in zip(before, rows)], FadeIn(names))
        self.say('Elimination means adding or subtracting equations so that an unknown '
                 'disappears.')

        # (A1) + (A2)
        first = grid_eq('g:x', '+', 'g:y', '+', 'g:z', '=', 'b:15')
        second = grid_eq('g:-x', '+', 'g:y', '', '', '=', 'b:-1')
        a4 = grid_eq('', '', 'g:2y', '+', 'g:z', '=', 'b:14')
        a4_row = self.combine(rows[0], rows[1], first, second, a4, '(A1) + (A2)',
                              'Add the first two equations.',
                              'The x terms cancel, leaving two y plus z equals fourteen.',
                              'A4', 2.3 - 3*0.75)

        # (A3) - 3(A2)
        first = grid_eq('g:-3x', '', '', '+', 'g:z', '=', 'b:-1')
        second = grid_eq('g:-3x', '+', 'g:3y', '', '', '=', 'b:-3')
        a5 = grid_eq('', '', 'g:-3y', '+', 'g:z', '=', 'b:2')
        a5_row = self.combine(rows[2], rows[1], first, second, a5, r'(A3) $-$ 3 $\times$ (A2)',
                              'Now multiply the second equation by three, and subtract it '
                              'from the third.',
                              'The x terms cancel again: minus three y plus z equals two.',
                              'A5', 2.3 - 4*0.75, sign='-')

        # (A4) - (A5)
        first = grid_eq('', '', 'g:2y', '+', 'g:z', '=', 'b:14')
        second = grid_eq('', '', 'g:-3y', '+', 'g:z', '=', 'b:2')
        last = grid_eq('', '', 'g:5y', '', '', '=', 'b:12')
        self.combine(a4_row, a5_row, first, second, last, r'(A4) $-$ (A5)',
                     'Two equations, two unknowns. Subtract one from the other.',
                     'This time z cancels. Five y equals twelve.',
                     None, None, sign='-', column=4)

        self.clear_all()
        y = eq('g:y', '=', 'b:12', '/', '5', '=', 'r:2.4', size=56)
        x = eq('g:x', '=', 'g:y', '+', 'b:1', '=', 'r:3.4', size=56)
        z = eq('g:z', '=', 'b:14', '-', '2', 'g:y', '=', 'r:9.2', size=56)
        stack(y, x, z, top=1.3, x=-1.5, gap=1.2)
        self.say('So y is two point four.', Write(y))
        self.say('Put y back into the second equation to find x.', Write(x))
        self.say('And into equation A4 to find z.', Write(z))
        self.say('These are the same answers that substitution gave us.',
                 *[Circumscribe(e[-1], color=COLORS['y']) for e in (y, x, z)], run_time=2)
        self.finish()

    def combine(self, from1, from2, first, second, result, heading, ask, tell, name, y,
                sign='+', column=0):
        """Show one elimination step at the bottom, then file the result above."""
        stack(first, second, result, top=-1.6, x=1.5, gap=0.75)
        result.shift(DOWN*0.15)
        what = Tex(heading, font_size=40, color=COLORS['y'])
        what.move_to([0, equals(first).get_y(), 0]).to_edge(LEFT, buff=0.4)
        plus = MathTex(sign, font_size=48, color=COLORS['y'])
        plus.move_to([-3.5, equals(second).get_y(), 0])
        rule = Line([-3.7, 0, 0], [3.2, 0, 0], color=GRAY_B)
        rule.set_y((equals(second).get_y() + equals(result).get_y())/2)
        self.say(ask, TransformFromCopy(from1, first), TransformFromCopy(from2, second),
                 FadeIn(what, plus), Create(rule))
        cancel = VGroup(*[Line(t.get_corner(DL) + [-0.06, -0.06, 0], t.get_corner(UR) + [0.06, 0.06, 0],
                               color=COLORS['r'], stroke_width=5)
                          for t in (first[column], second[column])])
        self.say(tell, Succession(Create(cancel, run_time=0.8), Write(result, run_time=1.2)),
                 run_time=2)
        if name is None:
            return None
        row = result.copy()
        row.shift([0, y - equals(row).get_y(), 0])
        self.play(ReplacementTransform(result, row), FadeIn(self.tag(name, row)),
                  FadeOut(first, second, what, plus, rule, cancel), run_time=1)
        return row


class MatrixInverse(BookScene):
    def construct(self):
        self.title('Solving with Matrices')

        rows = shelf_rows()
        stack(*rows, top=2.2, x=0.6, gap=0.75)
        self.say('Matrices are a shorthand for writing down a linear system.',
                 LaggedStart(*[Write(r) for r in rows], lag_ratio=0.3))

        a = matrix([[1, 1, 1], [-1, 1, 0], [-3, 0, 1]])
        v = matrix([['g:x'], ['g:y'], ['g:z']])
        b = matrix([['b:15'], ['b:-1'], ['b:-1']])
        sign = MathTex('=', font_size=48)
        VGroup(a, v, sign, b).arrange(RIGHT, buff=0.3).move_to([0, -1.25, 0])

        entries = a.get_entries()
        zeros = VGroup(entries[5], entries[7])
        sources = [(r, i) for r in rows for i in (0, 2, 4)]
        moves = [TransformFromCopy(r[i], entries[k]) for k, (r, i) in enumerate(sources)
                 if k not in (5, 7)]
        self.say('Collect the nine coefficients into a square matrix.',
                 FadeIn(a.get_brackets()), *moves)
        zeros.set_color(COLORS['y'])
        self.say('If an unknown is missing from an equation, its coefficient is zero.',
                 FadeIn(zeros, scale=2))
        self.say('The unknowns go in one column, and the constants in another.',
                 FadeIn(v, shift=UP*0.5), FadeIn(sign), FadeIn(b, shift=UP*0.5))
        under = VGroup(*[MathTex(t, font_size=44).next_to(m, DOWN, buff=0.25)
                         for t, m in ((r'\mathtt{A}', a), (r'\mathtt{b}', b))])
        self.say('Call the matrix A, and the column of constants b.', FadeIn(under),
                 zeros.animate.set_color(WHITE))

        # Inverse
        self.play(FadeOut(*rows), run_time=0.5)
        system = VGroup(a, v, sign, b, under)
        self.play(system.animate.scale(0.75).move_to([0, 1.7, 0]), run_time=0.8)
        one = Tex('1. Inverse', font_size=40, color=COLORS['y']).move_to([-4.9, -1.2, 0])
        press = MathTex(r'\mathtt{[A]^{-1} * b}', '=', font_size=52)
        answer = matrix([['r:3.4'], ['r:2.4'], ['r:9.2']])
        VGroup(press, answer).arrange(RIGHT, buff=0.3).move_to([0.5, -1.2, 0])
        self.say('A calculator can solve this. One way is to multiply the inverse of A by b.',
                 FadeIn(one), Write(press))
        self.say('Out come x, y and z, all at once.', FadeIn(answer, shift=LEFT*0.3))
        self.play(FadeOut(one, press, answer), run_time=0.6)

        # rref
        two = Tex(r'2. $\mathtt{rref}$', font_size=40, color=COLORS['y']).move_to([-5.4, 0, 0])
        aug = matrix([[1, 1, 1, 'b:15'], [-1, 1, 0, 'b:-1'], [-3, 0, 1, 'b:-1']], size=40,
                     h_buff=0.95)
        arrow = MathTex(r'\xrightarrow{\mathtt{rref}}', font_size=44)
        reduced = matrix([[1, 0, 0, 'r:3.4'], [0, 1, 0, 'r:2.4'], [0, 0, 1, 'r:9.2']], size=40,
                         h_buff=0.95)
        VGroup(aug, arrow, reduced).arrange(RIGHT, buff=0.3).move_to([0, -1.5, 0])
        self.say('Another way is to attach b to the side of A, giving a three by four matrix.',
                 FadeIn(two), FadeIn(aug))
        self.say('The r-r-e-f function finds its reduced row echelon form.',
                 FadeIn(arrow), FadeIn(reduced.get_brackets()),
                 TransformFromCopy(aug.get_entries(), reduced.get_entries()))
        unit = VGroup(*[reduced.get_columns()[i] for i in range(3)])
        boxes = VGroup(SurroundingRectangle(unit, color=GRAY_B, buff=0.12),
                       SurroundingRectangle(reduced.get_columns()[3], color=COLORS['r'], buff=0.12))
        self.say('The left part becomes the unit matrix, and the last column is the answer.',
                 Create(boxes))
        self.play(FadeOut(two, aug, arrow, reduced, boxes), run_time=0.6)

        # Matlab
        three = Tex('3. Matlab', font_size=40, color=COLORS['y']).move_to([-5.2, 0, 0])
        code = VGroup(*[Text(t, font='Menlo', font_size=26) for t in
                        ('A = [1, 1, 1; -1, 1, 0; -3, 0, 1];', 'b = [15; -1; -1];', r'A \ b')])
        code.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([-1.6, -1.6, 0])
        answer = matrix([['r:3.4'], ['r:2.4'], ['r:9.2']]).move_to([4.6, -1.6, 0])
        self.say('In Matlab, type in the matrix and the vector, then use a backslash.',
                 FadeIn(three), LaggedStart(*[AddTextLetterByLetter(c) for c in code],
                                            lag_ratio=1), run_time=4)
        self.say('However you do it, the shelves are three point four, two point four, '
                 'and nine point two feet long.', FadeIn(answer, shift=LEFT*0.3))
        self.finish()


class ComplexCoefficients(BookScene):
    def construct(self):
        self.title('Complex Coefficients on a TI-83 or TI-84')

        parts = VGroup(*[SVGMobject(str(INTRODUCTION / f'{n}.svg')).set_color(WHITE)
                         .scale_to_fit_width(4) for n in ('capacitor', 'inductor')])
        parts.arrange(RIGHT, buff=2.5).move_to([0, 0.9, 0])
        terms = VGroup(*[MathTex(t, font_size=64, color=COLORS['y']).move_to([p.get_x(), -1.1, 0])
                         for t, p in zip((r'\frac{1}{\jmath\omega C}', r'\jmath\omega L'), parts)])
        self.say('Circuits with capacitors and inductors give us complex coefficients.',
                 FadeIn(parts), FadeIn(terms, shift=UP*0.3))
        self.clear_all()
        rule = MathTex(r'a + \jmath b', r'\;\rightarrow\;', font_size=60)
        rule[0][0].set_color(COLORS['g'])
        rule[0][3].set_color(COLORS['y'])
        block = matrix([['g:a', 'y:-b'], ['y:b', 'g:a']], size=60, h_buff=1.4, v_buff=1,
                       align=ORIGIN)
        VGroup(rule, block).arrange(RIGHT, buff=0.3).move_to([0, 1.2, 0])
        self.say('Some calculators only allow real numbers in a matrix. But there is a trick.',
                 Write(rule[0]))
        self.say('Replace each complex number with a two by two matrix of real numbers.',
                 Write(rule[1]), FadeIn(block, shift=LEFT*0.3))
        ex = MathTex(r'7 - \jmath 10', r'\;\rightarrow\;', font_size=60)
        ex[0][0].set_color(COLORS['g'])
        VGroup(ex[0][1], ex[0][3:]).set_color(COLORS['y'])
        ex_block = matrix([['g:7', 'y:10'], ['y:-10', 'g:7']], size=60, h_buff=1.4, v_buff=1,
                          align=ORIGIN)
        VGroup(ex, ex_block).arrange(RIGHT, buff=0.3).move_to([0, -1.5, 0])
        self.say('For example, in seven minus j ten, a is seven and b is minus ten.',
                 Write(ex), FadeIn(ex_block))
        self.clear_all()

        # The full example
        small = matrix([['g:7-\\jmath 10', 'y:-7', r'b:-4.5886-\jmath 6.5532'],
                        ['g:-7', r'y:10+\jmath 6', 'b:0']], size=38, h_buff=2.7, v_buff=0.8,
                       align=ORIGIN)
        small.move_to([0, 1.9, 0])
        self.say('Here is a whole system: two equations, with the constants in the last column.',
                 FadeIn(small))
        big = matrix([['g:7', 'g:10', 'y:-7', 'y:0', 'b:-4.5886', 'b:6.5532'],
                      ['g:-10', 'g:7', 'y:0', 'y:-7', 'b:-6.5532', 'b:-4.5886'],
                      ['g:-7', 'g:0', 'y:10', 'y:-6', 'b:0', 'b:0'],
                      ['g:0', 'g:-7', 'y:6', 'y:10', 'b:0', 'b:0']],
                     size=36, h_buff=1.55, v_buff=0.65, align=ORIGIN).move_to([0, -1, 0])
        cells = big.get_entries()

        def part(r, c):
            return VGroup(*[cells[6*(2*r+i) + 2*c+j] for i in (0, 1) for j in (0, 1)])

        source = small.get_entries()
        moves = [TransformFromCopy(source[3*r+c], part(r, c)) for r in (0, 1) for c in (0, 1, 2)]
        self.say('Every entry grows into a two by two block, so two by three becomes four by six.',
                 FadeIn(big.get_brackets()), LaggedStart(*moves, lag_ratio=0.3), run_time=4)
        outline = VGroup(*[SurroundingRectangle(part(r, c), color=GRAY_C, buff=0.1, stroke_width=2)
                           for r in (0, 1) for c in (0, 1, 2)])
        self.say('These are all real numbers, so the calculator is happy.', Create(outline))

        self.play(FadeOut(small, outline), big.animate.scale(0.8).move_to([0, 1.8, 0]),
                  run_time=1)
        out = matrix([[1, 0, 0, 0, 'r:0.4903', 'r:0.7979'], [0, 1, 0, 0, 'r:-0.7979', 'r:0.4903'],
                      [0, 0, 1, 0, 'r:0.0059', 'r:0.5621'], [0, 0, 0, 1, 'r:-0.5621', 'r:0.0059']],
                     size=36, h_buff=1.55, v_buff=0.65, align=ORIGIN).scale(0.8).move_to([0, -1.2, 0])
        arrow = MathTex(r'\big\downarrow\;\mathtt{rref}', font_size=40).move_to([0, 0.3, 0])
        self.say('Use r-r-e-f as before.', FadeIn(arrow), FadeIn(out, shift=DOWN*0.3))

        cells = out.get_entries()
        marks = VGroup(*[SurroundingRectangle(VGroup(cells[r*6+4], cells[r*6+10]),
                                              color=COLORS['y'], buff=0.1) for r in (0, 2)])
        i1 = eq('g:I_1', '=', 'r:0.4903', 'r:-', r'r:\jmath 0.7979')
        i2 = eq('g:I_2', '=', 'r:0.0059', 'r:-', r'r:\jmath 0.5621')
        VGroup(i1, i2).arrange(RIGHT, buff=1.2).move_to([0, -3.2, 0])
        self.say('The answers are two by two blocks as well. The first column of each block holds '
                 'a, then b.', Create(marks))
        self.say('So we can read off the two complex currents.',
                 TransformFromCopy(VGroup(cells[4], cells[10]), i1),
                 TransformFromCopy(VGroup(cells[16], cells[22]), i2))
        self.finish()
