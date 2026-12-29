# IHT community

Help, documentation and feedback for the IHT school platform: my.iht, lms.iht, library.iht, admission.iht and IHT ID.

**Documentation: <https://interhousedev.github.io/iht-community/>**

## What to do where

| You want | Go to |
|---|---|
| Ask a question | [Discussions](https://github.com/interhousedev/iht-community/discussions) |
| Report a bug, suggest an idea, fix the docs | [Issues](https://github.com/interhousedev/iht-community/issues/new/choose) |
| Get help with your account | [@ihtsupport](https://t.me/ihtsupport) on Telegram |
| Report a security problem | [SECURITY.md](SECURITY.md) |

**Everything here is public.** Never post passwords, codes, tokens, student names, marks or screenshots with personal data.

## What this repository is not

It has no source code of the platform. It is not a place for requests about one person's marks, account or records.

## Build the docs

```bash
uv run --no-project --with mkdocs-material==9.8.1 mkdocs build --strict
```

Pages with `draft: true` in their front matter are left out of the site.

See [CONTRIBUTING.md](CONTRIBUTING.md), [SUPPORT.md](SUPPORT.md) and the [Code of Conduct](CODE_OF_CONDUCT.md).
