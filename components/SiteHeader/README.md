The bar at the top of every page: the logo, up to four links and one small button.

- At the top of a page it is clear, so the hero's yellow runs behind it.
- On the way down it slides out of sight. On the way up it comes back in yellow, on a thick rule.
- It stays while its menu is open or the keyboard is in it.
- Under 760px the links move into a menu. The browser opens and closes it (`popover`), so it works without a script.

`site.js` sets `data-at-top` and `data-hidden`. Without it the header is a plain yellow bar that stays.

Start the page with the skip link, and give `main` the id it points at. Mark the logo's image with the site's name and "home".
