# Quwwat Group website

The group website for Quwwat Group: Development and Investment Management, with two projects,
Mountain Courtyard and Good Hope Luxury Builders. It is a static site (HTML, CSS and a little JavaScript)
with no build tools to install. Any web host can serve it, including GitHub Pages.

## Pages

| Page | File |
| --- | --- |
| Home, with the animated slider | `index.html` |
| About us | `about.html` |
| Development | `development.html` |
| Investment Management | `investment-management.html` |
| Projects | `projects.html` |
| Mountain Courtyard | `mountain-courtyard.html` |
| Good Hope Luxury Builders | `good-hope.html` |
| Contact us, with the enquiry form | `contact.html` |

## See it on your computer

Double-click `start.bat`, or run:

```
python serve.py
```

Then open http://localhost:5180/ in your browser.

## Making changes

- **Page text, navigation and footer:** edit `tools/build_pages.py`, then run `python tools/build_pages.py`.
  The script rebuilds all eight `.html` files and overwrites them, so changes made directly in the
  `.html` files are lost the next time it runs.
- **Look and layout:** `assets/css/style.css`. Colours and fonts are set at the top of the file.
- **Slider, menu, gallery and form behaviour:** `assets/js/main.js`.
- **Pictures:** `tools/prepare_images.py` copies the Mountain Courtyard renders from the Mountain Courtyard
  project and makes web-sized versions of them. The Good Hope picture is an illustration, drawn by
  `tools/make_good_hope_art.py` and turned into WebP files by opening
  http://localhost:5180/tools/render-art.html while `serve.py` is running.

## Before launch

These are placeholders and must be replaced:

- **Email address:** `EMAIL` in `tools/build_pages.py` and `ENQUIRY_EMAIL` in `assets/js/main.js`.
  The form opens the visitor's email app with the message filled in. There is no server behind it.
- **Phone number and office address:** on the Contact page. The Mountain Courtyard page also needs the
  venue's full address. Both are in `tools/build_pages.py`.
- **Good Hope Luxury Builders:** location, details and real photographs. The current picture is an illustration.
- **Text:** all copy is a draft. Text marked with a "Placeholder" note needs approved wording.
- **Mountain Courtyard link:** `MC_SITE` in `tools/build_pages.py` points to the Mountain Courtyard website.
  Update it if that website moves to a different address.

## Publishing

Upload everything except `tools/`, `serve.py`, `start.bat` and this README. Those are only needed on your computer.
