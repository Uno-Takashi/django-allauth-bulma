# Options

All options are in one setting. Every option can be left out.

```python
ALLAUTH_BULMA = {
    "SITE_NAME": "Bookshop",
    "LOGO": "bookshop/logo.svg",
    "HOME_URL": "/",
    "COLOR_SCHEME": "auto",
    "STYLESHEETS": ["bookshop/accounts.css"],
}
```

| Option | Default | |
|---|---|---|
| `SITE_NAME` | the name of the [site](https://docs.djangoproject.com/en/stable/ref/contrib/sites/), or the host | The name above the forms. `""` for none |
| `LOGO` | none | A picture in place of the name: its name among the static files, or an address. The name becomes its text for screen readers |
| `HOME_URL` | `"/"` | Where the name and the logo lead to |
| `COLOR_SCHEME` | `"auto"` | `"light"` or `"dark"` for one look. `"auto"` follows the system of the visitor |
| `STYLESHEETS` | none | A list of your own stylesheets, loaded after that of the theme |

`manage.py check` finds unknown options and wrong values.

## Colours

Bulma makes its colours from [variables](https://bulma.io/documentation/features/css-variables/) for the hue, the
saturation and the lightness. Set them in a stylesheet of your own:

```css
/* bookshop/static/bookshop/accounts.css */
:root {
    --bulma-primary-h: 262deg;
    --bulma-primary-s: 60%;
    --bulma-primary-l: 45%;
    --bulma-radius: 0;
}
```

