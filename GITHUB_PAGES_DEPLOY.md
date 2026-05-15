# GitHub Pages Deployment

This folder is ready to upload as a static GitHub Pages site. It uses only HTML, CSS, JavaScript, SWF files, and Ruffle loaded from `https://unpkg.com/@ruffle-rs/ruffle`.

## 1. Create a GitHub Repository

1. Sign in to GitHub.
2. Create a new repository, for example `lanna-dhamma-archive`.
3. Keep it public if you want to use the standard free GitHub Pages flow.
4. Do not initialize it with another site generator.

## 2. Upload the Files

Upload the contents of this folder, not the parent folder:

```text
80dhamlanna_ruffle/
```

The repository root should contain:

```text
.nojekyll
index.html
README.md
BLOGGER_IFRAME_EMBED.html
GITHUB_PAGES_DEPLOY.md
assets/
lessons/
tools/
```

You can upload through the GitHub web interface or push with Git. Do not modify the original SWF source folder; this archive uses the copied SWFs in `assets/swf/`.

## 3. Enable GitHub Pages

1. Open the repository on GitHub.
2. Go to `Settings`.
3. Open `Pages`.
4. Under `Build and deployment`, choose `Deploy from a branch`.
5. Branch: `main`.
6. Folder: `/ (root)`.
7. Save.

GitHub will publish the site after the Pages build finishes.

## 4. Open the GitHub Pages URL

The URL will usually look like:

```text
https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/
```

Check these routes:

```text
https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/
https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/lessons/00-introdhamlanna.html
https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/assets/swf/00-introdhamlanna.swf
```

## 5. Paste the iframe into Blogger

1. Open `BLOGGER_IFRAME_EMBED.html`.
2. Copy the iframe snippet.
3. Replace `YOUR-USERNAME` and `YOUR-REPOSITORY` with your GitHub Pages URL.
4. In Blogger, create or edit a Page.
5. Switch to HTML view.
6. Paste the iframe code.
7. Publish the Blogger page.

Recommended iframe snippet:

```html
<iframe
  src="https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/"
  title="อักษรธรรมล้านนา - Lanna Dhamma Script Learning Archive"
  width="100%"
  height="900"
  style="border:0; width:100%; min-height:900px;"
  loading="lazy"
  allowfullscreen>
</iframe>
```

## Notes

- `.nojekyll` is included so GitHub Pages serves the static files directly.
- All local site paths are relative and work under a repository subpath.
- Ruffle is loaded from `https://unpkg.com/@ruffle-rs/ruffle`, so viewers need internet access.
- The archive is fully static and does not use npm or a build step.
