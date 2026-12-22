"""Run uv run build.py to rebuild the combined Stylus UserCSS."""
import json
import re
from pathlib import Path

root = Path(__file__).parent
styles = root / "styles"
default = "oklch-cream"
files = sorted(styles.glob("*.user.css"), key=lambda p: (
    p.name != default + ".user.css", p.name.startswith("morandi-"),
    not p.name.startswith("oklch-"), p.name))
options = {}
for path in files:
    source = path.read_text()
    key = path.name.removesuffix(".user.css")
    label = re.search(r"@name\s+微信读书｜(.+)", source)[1]
    paper = re.findall(r"background-color: (.+?) !important;", source)
    ink = re.search(r"\n    color: (.+?) !important;", source)[1]
    name = f"{key.replace('-', '_')}:{label}" + ("*" if key == default else "")
    options[name] = f"--wr-base: {paper[0]}; --wr-ink: {ink};"
    if len(paper) > 1:
        options[name] += f" --wr-wide: {paper[-1]};"

assert files[0].name == default + ".user.css"
template = files[0].read_text()
rules = template[template.index("@-moz-document"):]
rules = re.sub(r"(    background-color: .*?;\n)+",
               "    background-color: var(--wr-paper) !important;\n", rules)
rules = rules.replace("color: " + re.search(r"\n    color: (\S+)", rules)[1],
                      "color: var(--wr-ink)")
rules = rules.replace("  /* Include", """  .wr_whiteTheme {
    /*[[palette]]*/
    --wr-paper: var(--wr-base);
  }

  @supports (color: oklch(90% 0.02 95)) {
    .wr_whiteTheme {
      --wr-paper: var(--wr-wide, var(--wr-base));
    }
  }

  /* Include""")
metadata = """/* ==UserStyle==
@name           微信读书｜纸色合集
@namespace      github.com/adonisly/weread-stylus
@version        1.0.0
@description    在 Stylus 的「阅读配色」菜单切换微信读书浅色阅读页的纸色和字色
@author         adonisly
@homepageURL    https://github.com/adonisly/weread-stylus
@updateURL      https://raw.githubusercontent.com/adonisly/weread-stylus/main/weread.user.css
@license        MIT
@preprocessor   uso
@var select palette "阅读配色" """
(root / "weread.user.css").write_text(
    metadata + json.dumps(options, ensure_ascii=False, indent=2)
    + "\n==/UserStyle== */\n\n" + rules)
