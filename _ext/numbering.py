"""Number every figure, table and Example box by chapter (Fig. 7.3, Example 7.2).

The chapter number comes from the file name, so chapter-7.md gives 7.x and
chapter-8-prelude.md shares its numbers with chapter-8.md. Boxes are numbered
when their title is exactly "Example" or "Examples".

To link to an example by number, give it a name and refer to it with {ref}:

    ```{admonition} Example
    :name: ex:my-example
    ```

    As we saw in {ref}`ex:my-example`, ...
"""
import re
from collections import Counter
from docutils import nodes
from sphinx.transforms import SphinxTransform

CHAPTER = re.compile(r'chapter-(\d+)')


class Numbering(SphinxTransform):
    default_priority = 500
    def apply(self, **kwargs):
        for fig in self.document.findall(nodes.figure):
            if not any(isinstance(c, nodes.caption) for c in fig):
                # Sphinx does not number a figure with a blank caption; use an invisible character
                fig.insert(1, nodes.caption('', '\u200b'))
                fig['classes'].append('no-caption')
        m = CHAPTER.match(self.env.docname)
        if not m:
            return
        n = 0
        for box in self.document.findall(nodes.admonition):
            title = box.next_node(nodes.title)
            if title is not None and re.match(r'Examples?$', title.astext()):
                n += 1
                title += nodes.Text(' %s.%d' % (m[1], n))
                box['example_number'] = 'Example %s.%d' % (m[1], n)


def label_examples(app, doctree):
    """Let {ref} show the number of a named Example box."""
    env = app.env
    std = env.get_domain('std')
    for box in doctree.findall(nodes.admonition):
        if 'example_number' in box:
            for name in box['names']:
                std.labels[name] = (env.docname, box['ids'][0], box['example_number'])


def by_chapter(app, env):
    """Turn Sphinx's book-wide numbers into chapter.number. A prelude shares its chapter's numbers."""
    items = [(num, kind, doc, id_) for doc, kinds in env.toc_fignumbers.items()
             for kind, ids in kinds.items() for id_, num in ids.items()]
    count = Counter()
    for num, kind, doc, id_ in sorted(items):
        m = CHAPTER.match(doc)
        if m:
            count[kind, m[1]] += 1
            env.toc_fignumbers[doc][kind][id_] = (int(m[1]), count[kind, m[1]])


def setup(app):
    app.add_transform(Numbering)
    app.connect('doctree-read', label_examples)
    app.connect('env-check-consistency', by_chapter)
    return {'parallel_read_safe': True}
