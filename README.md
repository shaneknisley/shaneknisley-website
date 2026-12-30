# shaneknisley.com

The source and built files for [shaneknisley.com](https://shaneknisley.com), Shane Knisley's personal website. It is a static site: plain HTML, CSS and a little JavaScript, hosted on Amazon S3 behind CloudFront.

| Folder | What it holds |
| --- | --- |
| `site/` | The finished website. These are the files that get hosted. |
| `src/` | What `site/` is built from: the original pages, styles, images and the build script. |
| `artwork/` | Full-size PNG originals of the badges, shields, logo, headshot and family images. The website uses smaller copies. |

## Changing the site

Edit the files in `src/`, not `site/`, because each build replaces `site/` completely. Then run:

```
pip install pillow
python3 src/build.py
```

The build also writes `preview/`, which holds the main pages in one file for a quick look. It is not committed.

- `src/original/` has the base pages. `src/build.py` adds the newer sections to them.
- `src/orville/`, `src/orville_updates.py`, `src/orville_records.py` (the National Archives findings), `src/orville_map.py` (the campaign map) and `src/orville_wording.py` (the final wording pass) make the memorial page, `orville-knisley.html`.
- When the CSS or JavaScript changes, raise the number in `site-v9` everywhere in `src/build.py`, so browsers don't mix old and new files.

## Publishing

Pushing here does not update the live website. To publish:

1. Upload the contents of `site/` to the root of the S3 bucket. Leave everything else in the bucket alone.
2. Create a CloudFront invalidation for `/*`.

## About the artwork

The New Mexico Tech shields and the Army course badges are custom commemorative designs, not credentials issued by the university or the Army. AWS and ISC2 certification badges belong to their owners.

This repository is public. Private service records and family documents do not belong in it.
