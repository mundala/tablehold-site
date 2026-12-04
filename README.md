# Tablehold site

The owner-facing landing page for [Tablehold](https://github.com/mundala/tablehold), a booking site a
small business owns outright. Plain static HTML, no build step.

## What is here

```text
index.html     the landing page
images/        screenshots, icon and wordmark used by the landing page
examples/      five sample booking pages for fictional venues
pilot/         pilot agreement draft and the owner intake form script
review/        design and code review notes
```

## Sample booking pages

`examples/` shows five ways a Tablehold booking page can look: Little Wren Coffee and Saltbush
Bakehouse (cafes), Ottoline and Lumbre Cantina (restaurants), and The Brass Hour (bar). The venues are
made up. The booking flow is the same on each; colours, type and layout differ. The forms send
nothing.

Photos are real, from Wikimedia Commons, and each page credits its photos in the footer.

To change or rebuild them, edit `examples/build.py` and run:

```sh
cd examples && python3 build.py
```

## Preview locally

```sh
python3 -m http.server 8822 --bind 127.0.0.1
```

Then open <http://127.0.0.1:8822> and <http://127.0.0.1:8822/examples/>.
