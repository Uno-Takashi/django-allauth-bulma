// The stylesheet and licence of Bulma.
export const NOTICES = [{ name: 'Bulma', dir: 'bulma', used: 'The stylesheet' }];

export function sheets(read) {
  const { version } = JSON.parse(read('bulma/package.json'));
  const css = {
    source: read('bulma/css/bulma.css'),
    dark: ['[data-theme=dark]', '.theme-dark'],
    light: ['[data-theme=light]', '.theme-light'],
  };
  return [{ name: 'bulma', title: `Bulma ${version}`, css }];
}
