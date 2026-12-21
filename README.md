# ~/ Nakul Lagwal

My personal website, built with Hugo and ntheme.

https://nlagwal.github.io/

## Architecture

- Static HTML and CSS
- Custom Hugo theme: ntheme
- Self-hosted Inter and Blex Mono fonts
- Automatic light and dark palettes
- Minimal, progressively enhanced JavaScript
- Locally generated social preview cards
- GitHub Pages hosting

## Development

Requires Hugo Extended 0.163.3 or newer.

Start the development server:

    hugo server -D

Generate a production build:

    hugo --gc --minify

Production output is generated in public/.

## Content

    content/
    ├── projects/
    ├── contributions/
    ├── posts/
    ├── interests/
    └── resume.md

Create a new article:

    hugo new content posts/article-name.md

Articles are drafts by default. Set draft = false to publish.

Set toc = true to enable the table of contents.

## Theme

ntheme is maintained within this repository.

See themes/ntheme/README.md for its architecture and upstream attribution.

## Licensing

The theme is licensed under MIT and retains the original upstream
copyright notices. Fonts retain their respective licences.

Personal content and photography are separate from the theme licence.
