# Data credits and licensing

All country/capital/region/border data, and the localized name files,
now live in
[ovos-skill-geography](https://github.com/emkay-voice/ovos-skill-geography)
(this skill's dependency) - see that package's own `CREDITS.md` for
full attribution and licensing (mledoze/countries, ODbL-1.0; Unicode
CLDR via Babel/pycountry for localized names).

The maps on the screen are drawn by ovos-skill-geography's `maps.py` from
[Natural Earth](https://www.naturalearthdata.com/) outlines (public domain).

## Flags

`data/flags.json` holds the flags of the 194 countries from
[lipis/flag-icons](https://github.com/lipis/flag-icons), 4x3 version,
made by `tools/build_flags.py` (numbers rounded, ids prefixed). flag-icons
is released under the **MIT License**:

> Copyright (c) 2013 Panayiotis Lipiridis
>
> Permission is hereby granted, free of charge, to any person obtaining a copy
> of this software and associated documentation files (the "Software"), to deal
> in the Software without restriction, including without limitation the rights
> to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
> copies of the Software, and to permit persons to whom the Software is
> furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all
> copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
> IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
> FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
> AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
> LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
> OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
> SOFTWARE.

## This repo's own code

Apache-2.0, per `LICENSE`.
