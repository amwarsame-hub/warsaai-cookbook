# From Our Kitchen

359 recipes in 12 chapters, with an A to Z index by dish and ingredient. Live at https://cookbook.warsaai.com

The site is plain HTML, served from the root of `main` by GitHub Pages.

## Change something

1. Edit `data/recipes.json`, or `assets/style.css` for the look.
2. Run `python tools/build.py`. It rewrites every page.
3. Commit and push.

Don't edit the HTML files directly, because the next build replaces them.

Recipe fields: `t` title, `c` chapter, `by` creator, `s` servings, `i` ingredients, `m` method, `n` note, `u` links to the original, `photo` file name in `food/`, `l` detail (0 link only, 1 ingredients only, 2 full recipe).

To preview: `python -m http.server 8000`, then open http://localhost:8000

## Social links and policies

Add the Instagram, TikTok and Facebook addresses in `tools/social.py`. Policy wording is in `tools/policies.py`: it says the site collects nothing, so update it before adding analytics, forms, embeds or adverts.

## Credits

Food photos show similar dishes. They come from Wikimedia Commons under open licences, or from public-domain collections. Photographers and licences are on each recipe and in `credits.html`: keep them. Recipes link to their original authors. The typeface is Libre Caslon Text (SIL Open Font License).
