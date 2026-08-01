from pathlib import Path
t = Path("build_site.py").read_text(encoding="utf-8")
for s in ["home=False", "if home", "body_class", 'class="home"', "def render", "def make_page", "def page"]:
    print(repr(s), t.find(s))
i = t.find("home=False")
if i < 0:
    i = t.find("home=True")
print("--- context ---")
# find function that accepts home=
idx = 0
while True:
    j = t.find("home=", idx)
    if j < 0:
        break
    # print nearby def
    prev = t.rfind("\ndef ", 0, j)
    print(j, "prev def", t[prev:prev+80].replace("\n"," | "), "ctx:", t[j-30:j+50].replace("\n"," "))
    idx = j + 1
    if idx > 20000:
        # only early defs
        pass
