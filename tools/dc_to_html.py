"""Flatten a .dc.html design file into plain static HTML (expands sc-for loops and {{holes}})."""
import re, sys, json, subprocess

src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()

props = re.search(r"data-props='(.*?)'", s, re.S)
defaults = {k: v.get("default") for k, v in json.loads(props.group(1)).items() if isinstance(v, dict) and "default" in v} if props else {}

m = re.search(r"renderVals\(\)\s*\{\s*return\s*(\{.*\});\s*\}\s*\}\s*</script>", s, re.S)
vals = {}
if m:
    js = m.group(1).replace("this.props.accent ?? ", "")
    js = re.sub(r"this\.props\.\w+\s*\?\?\s*", "", js)
    out = subprocess.run(["node", "-e", f"console.log(JSON.stringify({js}))"], capture_output=True, text=True, check=True).stdout
    vals = json.loads(out)
vals = {**defaults, **vals}

body = re.search(r"<x-dc>(.*)</x-dc>", s, re.S).group(1)
head = re.search(r"<helmet>(.*?)</helmet>", body, re.S).group(1)
body = re.sub(r"<helmet>.*?</helmet>", "", body, flags=re.S)

def lookup(path, scope):
    cur = scope
    for part in path.split("."):
        cur = cur[part] if isinstance(cur, dict) else None
    return cur

def fill(text, scope):
    return re.sub(r"\{\{\s*([\w.$]+)\s*\}\}", lambda mm: str(lookup(mm.group(1), scope)) if lookup(mm.group(1), scope) is not None else "", text)

def expand(text, scope):
    pat = re.compile(r'<sc-for list="\{\{\s*([\w.]+)\s*\}\}" as="(\w+)"[^>]*>(.*?)</sc-for>', re.S)
    def rep(mm):
        items = lookup(mm.group(1), scope) or []
        return "".join(fill(mm.group(3), {**scope, mm.group(2): it}) for it in items)
    return fill(pat.sub(rep, text), scope)

title = re.search(r"<title>(.*?)</title>", s).group(1)
html = f"<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n<title>{title}</title>\n{head.strip()}\n</head>\n<body>\n{expand(body, vals).strip()}\n</body>\n</html>\n"
open(dst, "w").write(html)
