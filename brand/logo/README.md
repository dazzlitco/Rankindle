# Rankindle logo package

**Logo:** Rising Candles badge and the "Rankindle" wordmark. Three candles grow from left to right, the way rankings climb, and each one is lit, which is the "kindle" in the name.

## Files

| Folder | What's inside | Use it for |
| --- | --- | --- |
| `svg/` | Horizontal and stacked logos, regular and reversed versions, icon, square and maskable icons, wordmark only | Website, print, anything that needs to scale. Use these first. |
| `png/` | Logos 600 to 1200px wide and 1024px icons, all with transparent backgrounds | Docs, slides, email, platforms that don't accept SVG |
| `favicon/` | favicon.ico (16/32/48), favicon.svg, apple-touch-icon (180), icon-192, icon-512, icon-maskable-512, site.webmanifest | Website head tags |
| `social/` | OG image 1200×630, profile picture 800×800, banner 1500×500 (SVG and PNG) | Link previews, X, LinkedIn, YouTube, Facebook |

The text is converted to shapes in every file, so the Bricolage Grotesque font doesn't need to be installed.

## Colors

| Name | Hex | Role |
| --- | --- | --- |
| Ink Navy | #0F172A | Badge, wordmark |
| Spark Orange | #FF6A1A | Flames only |
| White | #FFFFFF | Candles, reversed wordmark |
| Button orange (site) | #C2410C | Buttons and links with white text. #FF6A1A is too light for small white text. |

## Rules

- **Clear space:** leave empty space around the logo at least as wide as the smallest candle's height.
- **Minimum size:** the horizontal logo should be at least 120px wide on screen. The icon can go down to 16px.
- **Backgrounds:** use the regular version on white or light gray. Use the reversed version on navy or dark photos.
- **Don't:** recolor the flames, stretch the logo, reorder the candles, add shadows or outlines, or set the wordmark in another font.

## Website head tags

```html
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#0F172A">
<meta property="og:image" content="https://rankindle.com/og-image-1200x630.png">
```

Copy the files in `favicon/` to the site's root folder (in Astro, `public/`).
