"""Show a YouTube video on a page.

    ```{animation} q9mDFXgXUHY
    What is a linear system?
    ```

The first line has the video's id, which is the part of its address after
"watch?v=". The text is the title that screen readers announce. Videos appear
on the website only, not in a PDF.
"""
import re
from html import escape

from docutils import nodes
from sphinx.util.docutils import SphinxDirective

# youtube-nocookie.com is YouTube's own address for players that set fewer cookies
HTML = """<iframe class="animation" src="https://www.youtube-nocookie.com/embed/{id}?rel=0"
 title="Animation: {title}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen"
 allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>"""


class Animation(SphinxDirective):
    required_arguments = 1
    has_content = True

    def run(self):
        self.assert_has_content()
        video = self.arguments[0]
        if not re.fullmatch(r'[\w-]{11}', video):
            raise self.error(f'Not a YouTube video id: {video}')
        title = escape(' '.join(self.content), quote=True)
        return [nodes.raw('', HTML.format(id=video, title=title), format='html')]


def setup(app):
    app.add_directive('animation', Animation)
    return {'parallel_read_safe': True}
