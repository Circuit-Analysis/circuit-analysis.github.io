"""Shared pieces for the animations that go with each chapter of the book.

Each chapter has its own folder with a main.py holding one scene per section.
To render every scene in a chapter (needs LaTeX, and the packages in
introduction/requirements.txt):

    cd animations/chapter-6
    manim -a main.py            (add -ql for a quick, low quality preview)

The videos go in the chapter's media folder. Their names start with the chapter
and the scene's place in main.py, such as 06_01_WhatIsALinearSystem.mp4, so keep
the scenes in the order of the book. Next to each video is an .srt
file with the narration and its timing, for captions or a voice-over script.
See voice.py for how to add the voice.
"""
import inspect
import re
from pathlib import Path

from manim import *

from introduction.main import CircuitAnalysisBase
from voice import length, plain, speak

# The book's colors, in shades that show up on a black background
COLORS = {'g': GREEN_C, 'b': BLUE_C, 'r': RED_C, 'y': YELLOW_C, 'd': GRAY_B,
          'o': ORANGE}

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
    constants, r for answers, y for emphasis, d for dimmed and o for orange.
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


class BookScene(CircuitAnalysisBase):
    """A scene for one section of the book."""

    def __init__(self, *args, **kwargs):
        config.output_file = self.video_name()
        super().__init__(*args, **kwargs)

    @classmethod
    def video_name(cls):
        """Number the video by chapter and by its place in the chapter's file."""
        path = Path(inspect.getfile(cls))
        chapter = path.parent.name.removeprefix('chapter-').zfill(2)
        scenes = re.findall(r'^class (\w+)\(BookScene\)', path.read_text(encoding='utf-8'), re.M)
        return f'{chapter}_{scenes.index(cls.__name__) + 1:02d}_{cls.__name__}'

    def title(self, text, duration=3.5):
        """Fly the section title in and out, then keep it small at the top."""
        scale = min(1.5, 12/Text(text).width)
        big, blue = self.define_objects(Text, Text, text, scale)
        self.narrate(text, duration)
        self.fly_in(big, blue, duration)
        self.heading = Text(text, font_size=28, color=GRAY_B).to_edge(UP, buff=0.35)
        self.play(FadeIn(self.heading), run_time=0.5)

    def narrate(self, text, duration):
        """Add the caption, and the voice if there is one. Returns the time it takes."""
        clip = speak(text)
        if clip:
            duration = length(clip)
            self.add_sound(str(clip))
        self.add_subcaption(plain(text), duration=duration)
        return duration

    def say(self, text, *animations, run_time=1.5):
        """Play animations while a line of narration is spoken.

        The scene waits until there has been time to say the whole line.
        """
        duration = self.narrate(text, max(len(plain(text).split())/WORDS_PER_SECOND, 1.5))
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
