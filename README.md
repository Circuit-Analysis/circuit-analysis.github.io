# Circuit Analysis

Source for the [Circuit Analysis](https://circuit-analysis.github.io) book.

## What to do when nothing else works

If the book won't build and the cause isn't obvious:

- Try deleting half the file and rebuilding.
- Try `jupyter-book clean .` to clean the build directory.

## Previewing the videos

YouTube videos show "Error 153" when a built page is opened straight from disk. To see them before publishing, run this from the top folder of the repo and leave it running:

```
python3 -m http.server --bind 127.0.0.1 -d _build/html
```

Then open <http://localhost:8000/intro.html>. Press Ctrl+C in the terminal to stop.
