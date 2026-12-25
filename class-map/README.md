# Terra class map

This folder is the editable public map used in the December 2 class release. The HTML, JavaScript, photos and map data are included. Changes on this branch are for development. Publishing to Ian’s live site is a separate step.

## Run on your computer

To try [Lead finder](../docs/terra-field-finder.md), run `python3 class-map/build_preview.py` from the repository root and open `class-map/Terra.local.html`. Choose **Try sample** for a walkthrough with all locations hidden.

From the root of the cloned repository, run:

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory class-map
```

Open [the local map](http://127.0.0.1:8000/) or [start in Austin](http://127.0.0.1:8000/?area=austin#/). On Windows, use `py -3` in place of `python3`. The public cave records load from this checkout. Background map tiles and external sources use the internet.

## Work in Claude Code

Open Claude Code in the cloned repository and create a feature branch from `team/class-map-dec2`. Start in this folder. Browse and map behavior lives in `app.js` and `catalog.js`. Austin cave descriptions, photos and access links live in `austin_pin_data.js`. The source circles and public waypoints are packaged under `data/`.

The simple preview serves the public map. Accounts, private uploads and personal pins use the worker in [static_demo/hosted](../apps/public_explore/static_demo/hosted/). Its SQLite migrations and tests are in the same folder. To test these features against disposable data with Node 24, run from the repository root:

```sh
node --test apps/public_explore/static_demo/hosted/worker.test.mjs
```

[Live map](https://terra-underground-map.cherishedmanta16.chatgpt.site/)
