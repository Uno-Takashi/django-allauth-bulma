# Limits

- **No switch between light and dark on the page.** The theme has no script. `COLOR_SCHEME` sets one look for all
  visitors.
- **E-mails** are those of allauth.
- **The pages of allauth's headless mode** are your own, so the theme has nothing to do there.
- **Logos of providers** come from [Simple Icons](https://simpleicons.org). Brands that do not allow it, such as
  Microsoft and LinkedIn, have their name only.
- **Forms with widgets of other packages**: text fields, selects, checkboxes and files have the look of Bulma. A
  widget with markup of its own needs its own stylesheet, for example in `STYLESHEETS`.
- **Checkboxes and radio buttons** are those of the browser in the colour of links. Bulma has none of its own.

Some colours differ from Bulma, because text needs a contrast of 4.5 to be read easily:

- Quiet text is a little darker than Bulma's weakest, and lighter in dark mode.
- The entry of the current page in the menu keeps its colour while the mouse is on it.
- So are hints in empty fields.

Tested are the engines of Chrome, Firefox and Safari in their current versions on Linux. The stylesheets use
`color-mix()`, `:has()` and cascade layers, which browsers have since December 2023.
