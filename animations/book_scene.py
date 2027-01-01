"""Shared pieces for the animations that go with each chapter of the book.

Each chapter has its own folder with a main.py holding one scene per section.
To render every scene in a chapter (needs LaTeX, and the packages in
introduction/requirements.txt):

    cd animations/chapter-6
    manim -a main.py            (add -ql for a quick, low quality preview)

The videos go in the chapter's media folder. Next to each video is an .srt
file with the narration and its timing, for captions or a voice-over script.
"""
from manim import *

from introduction.main import CircuitAnalysisBase

# The book's colors, in shades that show up on a black background
COLORS = {'g': GREEN_C, 'b': BLUE_C, 'r': RED_C, 'y': YELLOW_C, 'd': GRAY_B}

WORDS_PER_SECOND = 2.5


def _split(token):
    """'g:3x' -> ('g', '3x'). Tokens without a color letter stay white."""
    if len(token) > 1 and token[1] == ':' and token[0] in COLORS:
        return token[0], token[2:]
    return None, token


def _paint(mobject, color, tex):
    """Color a token. Only the unknown in a term like 3x is green."""
    if color is None or len(mobject) == 0:
        return
    if color == 'g' and len(tex) > 1 and tex[-1] in 'xyz':
        mobject[-1].set_color(COLORS[color])
    else:
        mobject.set_color(COLORS[color])


def eq(*tokens, size=48):
    """One equation, made of tokens that can be colored and moved separately.

    A letter in front of a token gives its color: g for unknowns, b for
    constants, r for answers, y for emphasis and d for dimmed.
    """
    pairs = [_split(t) for t in tokens]
    equation = MathTex(*[tex for _, tex in pairs], font_size=size)
    for part, (color, tex) in zip(equation, pairs):
        _paint(part, color, tex)
    return equation


def grid_eq(*cells, size=48):
    """An equation in columns: term, sign, term, sign, term, =, constant.

    Use '' for an empty cell. Rows made this way line up under each other.
    """
    pairs = [_split(c) for c in cells]
    boxes = []
    for i, (_, tex) in enumerate(pairs):
        width, align = ('1.5em', 'r') if i % 2 == 0 else ('1.7em', 'c')
        boxes.append(rf'\makebox[{width}][{align}]{{${tex}$}}')
    equation = MathTex(*boxes, font_size=size)
    for part, (color, tex) in zip(equation, pairs):
        _paint(part, color, tex)
    return equation


def equals(equation):
    """The equals sign of an equation made by eq() or grid_eq()."""
    return next(p for p in equation if p.tex_string.strip('{}$ ') in ('=',)
                or p.tex_string.endswith('{$=$}'))


def stack(*equations, top=2, x=0, gap=0.85):
    """Place equations under each other with their equals signs in line."""
    for i, equation in enumerate(equations):
        target = np.array([x, top - i*gap, 0])
        equation.shift(target - equals(equation).get_center())
    return VGroup(*equations)


def matrix(rows, size=44, h_buff=1.0, v_buff=0.7, align=DR):
    """A matrix in square brackets. Entries use the same color letters as eq()."""
    pairs = [[_split(str(c)) for c in row] for row in rows]
    m = Matrix([[tex for _, tex in row] for row in pairs], h_buff=h_buff, v_buff=v_buff,
               element_to_mobject_config={'font_size': size}, bracket_h_buff=0.18,
               element_alignment_corner=align)
    for entry, (color, _) in zip(m.get_entries(), [p for row in pairs for p in row]):
        if color:
            entry.set_color(COLORS[color])
    return m


class BookScene(CircuitAnalysisBase):
    """A scene for one section of the book."""

    def title(self, text, duration=3.5):
        """Fly the section title in and out, then keep it small at the top."""
        scale = min(1.5, 12/Text(text).width)
        big, blue = self.define_objects(Text, Text, text, scale)
        self.add_subcaption(text, duration=duration)
        self.fly_in(big, blue, duration)
        self.heading = Text(text, font_size=28, color=GRAY_B).to_edge(UP, buff=0.35)
        self.play(FadeIn(self.heading), run_time=0.5)

    def say(self, text, *animations, run_time=1.5):
        """Play animations while a line of narration is spoken.

        The scene waits until there has been time to say the whole line.
        """
        duration = max(len(text.split())/WORDS_PER_SECOND, 1.5)
        self.add_subcaption(text, duration=duration)
        if animations:
            run_time = min(run_time, duration)
            self.play(*animations, run_time=run_time)
            duration -= run_time
        self.wait(max(duration, 0) + 0.3)

    def clear_all(self):
        """Fade out everything except the heading."""
        rest = [m for m in self.mobjects if m is not self.heading]
        if rest:
            self.play(*[FadeOut(m) for m in rest], run_time=0.7)

    def finish(self):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1)
        self.wait(0.5)
