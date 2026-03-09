import re
import json

f = open("medicina.xml")
xml = f.read()
xml = re.sub(r"<b>(\s)*(\d+) ", r"@\2 ", xml)
conceitos = xml.split("@")

def processar_conceito(c):
    c = re.sub(r"SIN\.-", r"@SIN.-", c)
    c = re.sub(r"VAR\.-", r"@VAR.-", c)
    c = re.sub(r"Nota\.-", r"@Nota.-", c)

    c = re.sub(r'font="0">(\s)*(en|pt|es|la)', r"#\2", c)

    id_galego_dom = re.search(r"^(\d+) ([^<]*)", c)
    sin = re.search(r"@SIN\.-([^@#]+)", c)
    var = re.search(r"@VAR\.-([^@#]+)", c)
    nota = re.search(r"@Nota\.-([^@#]+)", c)
    traducoes = re.findall(r"#(en|es|pt|la) ([^#@]+)", c)

    res = {}
    id = id_galego_dom.group(1)
    galego = id_galego_dom.group(2)

    res['galego'] = galego

    for l, t in traducoes:
        tlist = re.findall(r"<i>(.*)</i>", t)
        res[l] = tlist

    if sin:
        sin_list = re.findall(r">\s*(.*?)\s*<", sin.group(1))
        res['sin'] = sin_list
    if var:
        var_list = re.findall(r">\s*(.*?)\s*<", var.group(1))
        res['var'] = var_list
    if nota:
        nota_list = re.findall(r">\s*(.*?)\s*<", nota.group(1))
        res['nota'] = nota_list

    return res, id

entries = {}

for c in conceitos[1:]:
    print('\n' + c)
    res, id = processar_conceito(c)
    entries[id] = res

f_out = open('medicina_xml.json', 'w', encoding='utf8')
json.dump(entries, f_out, indent=4, ensure_ascii=False)
f_out.close()