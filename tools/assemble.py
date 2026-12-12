"""Assemble index.html from tools/template.html, the Pokédex app CSS and the card snapshot.
Usage: python -I tools/assemble.py <pokedex_index.html> <komiya.json> <out index.html>
"""
import re, sys
here = __file__.rsplit("tools", 1)[0]
src, data, out = sys.argv[1:4]
css = re.search(r"<style>\n(.*?)</style>", open(src, encoding="utf-8").read(), re.S).group(1)
tpl = open(here + "tools/template.html", encoding="utf-8").read()
js = open(data, encoding="utf-8").read().replace("</", "<\\/")
html = tpl.replace("/*__BASECSS__*/", css.rstrip()).replace("/*__DATA__*/", js)
open(out, "w", encoding="utf-8", newline="\n").write(html)
print("wrote", out, len(html), "bytes")
