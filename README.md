# Jupiter Broadcasting Hugo theme

Shared theme for [jupiterbroadcasting.com](https://github.com/JupiterBroadcasting/jupiterbroadcasting.com) and
[archive.jupiterbroadcasting.com](https://github.com/JupiterBroadcasting/archive.jupiterbroadcasting.com), consumed as a
[Hugo Module](https://gohugo.io/hugo-modules/). History is carried over from `themes/jb` in the main site
(`git subtree split -P themes/jb`).

## Use it in a site

```toml
# config.toml
[module]
  [[module.imports]]
    path = "github.com/JupiterBroadcasting/jb-hugo-theme"
```

```sh
hugo mod get github.com/JupiterBroadcasting/jb-hugo-theme@<commit>
```

Requires Hugo >= 0.169.0 and Go (Hugo Modules use it to fetch). Defaults for every param the theme reads are in
[`hugo.toml`](hugo.toml); a site overrides only what differs, e.g. the archive sets
`params.support_url = "https://www.jupiterbroadcasting.com/membership/"`.

The theme also ships the emoji-tag content adapter (`content/tags/_content.gotmpl`). Each site keeps its own
`data/emoji_slugs.toml`, since the emoji tags in use differ per site.

## Branches and releases

All theme PRs merge into `main`, the default branch. Each site pins a theme release in `go.mod` and updates it by
hand, so a merge reaches a site only when that site moves its pin.

To release: create a GitHub release on `main` with the next `vX.Y.Z` tag (`gh release create vX.Y.Z --target main`),
then open a PR in each site that runs `hugo mod get github.com/JupiterBroadcasting/jb-hugo-theme@vX.Y.Z` and
`hugo mod tidy`. Releases so far are listed on the [releases page](https://github.com/JupiterBroadcasting/jb-hugo-theme/releases).

## Local development

Clone the theme next to the site repos and run a site with `make dev-theme`:

```text
jb-hugo-theme/
jupiterbroadcasting.com/
archive.jupiterbroadcasting.com/
```

`make dev-theme` sets `HUGO_MODULE_REPLACEMENTS` to the sibling checkout, so saving a theme file live-reloads the
site.

## CI

- `ci.yml`: every PR builds the archive site against the PR's theme (module replacement) and runs its
  e2e tests. The main site doesn't import this module yet, so it isn't tested.
