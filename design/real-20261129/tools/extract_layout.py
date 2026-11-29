# Layout.swift 의 배열 데이터를 그대로 읽어 JSON 으로 낸다(손으로 옮겨 적지 않기 위해).
# 쓰는 법: python extract_layout.py <Layout.swift> <out.json>
import json, re, sys

src = open(sys.argv[1], encoding="utf-8").read()

def body(name_pattern):
    """func/let 정의부터 다음 MARK 까지 잘라 낸다."""
    m = re.search(name_pattern, src)
    if not m:
        raise SystemExit("못 찾음: " + name_pattern)
    rest = src[m.start():]
    end = rest.find("// MARK:", 10)
    return rest if end < 0 else rest[:end]

def out(expr):
    m = re.fullmatch(r'[jt]\((".*")\)', expr.strip())
    if not m:
        raise SystemExit("모르는 결과 식: " + expr)
    return unq(m.group(1))

def unq(s):
    s = s.strip()
    assert s.startswith('"') and s.endswith('"'), s
    s = s[1:-1]
    s = s.replace('\\"', '"').replace("\\\\", "\\")
    s = re.sub(r"\\u\{([0-9A-Fa-f]+)\}", lambda m: chr(int(m.group(1), 16)), s)
    return s

FW = float(re.search(r"static let functionWeight = ([0-9.]+)", src).group(1))
BOTTOM_W = float(re.search(r"static let bottomRowWeight = ([0-9.]+)", src).group(1))

# 기능 열(functionColumn)
fc_src = re.search(r"private static let functionColumn: \[Key\] = \[(.*?)\n    \]", src, re.S).group(1)
function_column = []
for line in fc_src.strip().splitlines():
    line = line.strip().rstrip(",")
    if line.startswith("Key(id: \"backspace\""):
        function_column.append({"id": "backspace", "label": "⌫", "role": "backspace", "style": "function", "weight": FW, "swipes": {}})
    else:
        m = re.fullmatch(r'symbol\((".*?"), up: (".*?"), down: (".*?"), left: (".*?")\)', line)
        tap, up, down, left = map(unq, m.groups())
        function_column.append({"id": tap, "label": tap, "role": "character", "style": "function", "weight": FW,
                                "swipes": {"up": up, "down": down, "left": left}})

def parse_hangul():
    b = body(r"public static func hangul\(laughText")
    rows = []
    for row_src in re.findall(r"KeyRow\(\[\n(.*?)\n {12}\]\),", b, re.S):
        keys = []
        for line in row_src.strip().splitlines():
            line = line.strip()
            if line.startswith("//") or not line:
                continue
            line = line.rstrip(",")
            if line.startswith("consonant("):
                m = re.fullmatch(r'consonant\((".*?"), up: (.*?), down: (.*?), left: (.*?), right: (.*?)\)', line)
                tap = unq(m.group(1))
                keys.append({"id": tap, "label": tap, "role": "character", "style": "letter", "weight": 1,
                             "swipes": {"up": out(m.group(2)), "down": out(m.group(3)), "left": out(m.group(4)), "right": out(m.group(5))}})
            elif line.startswith("vowel("):
                # 꺾기(bends) 가 다음 줄에 이어질 수 있다
                keys.append({"_vowel": line})
            elif line.startswith("bends:"):
                keys[-1]["_vowel"] += " " + line
            elif line.startswith("functionColumn["):
                keys.append(function_column[int(re.search(r"\[(\d)\]", line).group(1))])
            else:
                raise SystemExit("모르는 줄: " + line)
        fixed = []
        for k in keys:
            if "_vowel" in k:
                v = k["_vowel"]
                g = lambda name: re.search(name + r': ("[^"]*"|nil)', v).group(1)
                tap = g("tap")
                bends = {}
                bm = re.search(r"bends: \[(.*)\]\)", v)
                if bm:
                    for a, c, r in re.findall(r"\[\.(\w+), \.(\w+)\]: (\"[^\"]*\")", bm.group(1)):
                        bends[a + "-" + c] = unq(r)
                fixed.append({"id": unq(g("id")), "label": unq(g("label")), "role": "character", "style": "letter", "weight": 1,
                              "tap": None if tap == "nil" else unq(tap),
                              "swipes": {"up": unq(g("up")), "down": unq(g("down")), "left": unq(g("left")), "right": unq(g("right"))},
                              "bends": bends})
            else:
                fixed.append(k)
        rows.append({"weight": 1, "inset": 0, "keys": fixed})
    # 아래 줄: KeyRow([ ... ], weight: bottomRowWeight)
    bottom = re.search(r"KeyRow\(\[(.*?)\], weight: bottomRowWeight\)", b, re.S).group(1)
    ids = re.findall(r'Key\(id: "(\w+)"|(globe)|languageKey\(to: \.(\w+)\)|space\(([0-9.]+)\)|(enter)', bottom)
    bkeys = []
    for kid, glb, lang, sp, ent in ids:
        if kid == "numbers":
            bkeys.append({"id": "numbers", "label": "123", "role": "page", "style": "function", "weight": 1, "swipes": {}})
        elif kid == "laugh":
            lt = re.search(r'public static let laughText = (".*?")', src).group(1)
            bkeys.append({"id": "laugh", "label": unq(lt), "role": "character", "style": "function", "weight": 1, "swipes": {}})
        elif glb:
            bkeys.append({"id": "globe", "label": "🌐", "role": "globe", "style": "function", "weight": 1, "swipes": {}, "symbol": "globe"})
        elif lang:
            bkeys.append({"id": "language", "label": "ABC" if lang == "english" else "가", "role": "page", "style": "function", "weight": 1, "swipes": {}})
        elif sp:
            bkeys.append({"id": "space", "label": "", "role": "space", "style": "letter", "weight": float(sp), "swipes": {}})
        elif ent:
            bkeys.append({"id": "enter", "label": "⏎", "role": "enter", "style": "accent", "weight": 1, "swipes": {}, "symbol": "return"})
    rows.append({"weight": BOTTOM_W, "inset": 0, "keys": bkeys})
    return rows

def parse_english():
    b = body(r"public static func english\(shift")
    lm = re.search(r'zip\(Array\("(\w+)"\), Array\("(\w+)"\)\)', b)
    row1 = [{"id": c, "label": c, "role": "character", "style": "letter", "weight": 1, "swipes": {"down": d}}
            for c, d in zip(lm.group(1), lm.group(2))]
    def letters(block):
        res = []
        Q = r'"(?:\\.|[^"\\])*"'
        for c, rest in re.findall(r'letter\("(\w)"((?:, (?:down|up): ' + Q + r')*), upper: u\)', block):
            sw = {k: unq(v) for k, v in re.findall(r'(down|up): (' + Q + ')', rest)}
            res.append({"id": c, "label": c, "role": "character", "style": "letter", "weight": 1, "swipes": sw})
        return res
    row2_src = re.search(r"let row2: \[Key\] = \[(.*?)\n        \]", b, re.S).group(1)
    row3_src = re.search(r"let row3: \[Key\] = \[(.*?)\n        \]", b, re.S).group(1)
    inset2 = float(re.search(r"KeyRow\(row2, inset: ([0-9.]+)\)", b).group(1))
    shift_w = float(re.search(r'Key\(id: "shift".*?weight: ([0-9.]+)', row3_src, re.S).group(1))
    bs_w = float(re.search(r'Key\(id: "backspace".*?weight: ([0-9.]+)', row3_src, re.S).group(1))
    row3 = ([{"id": "shift", "label": "⇧", "role": "shift", "style": "function", "weight": shift_w, "swipes": {}, "symbol": "shift"}]
            + letters(row3_src)
            + [{"id": "backspace", "label": "⌫", "role": "backspace", "style": "function", "weight": bs_w, "swipes": {}, "symbol": "delete.left"}])
    bottom = re.search(r"KeyRow\(\[(.*?)\], weight: bottomRowWeight\)", b, re.S).group(1)
    num_w = float(re.search(r'Key\(id: "numbers".*?weight: ([0-9.]+)\)', bottom).group(1))
    sp_w = float(re.search(r"space\(([0-9.]+)\)", bottom).group(1))
    per = re.search(r'Key\(id: "period".*?swipes: \[\.up: t\(("(?:\\"|[^"])*")\), \.down: t\(("[^"]*")\), \.left: t\(("[^"]*")\)\]', bottom, re.S)
    ent_w = float(re.search(r'Key\(id: "enter".*?weight: ([0-9.]+)\)', bottom).group(1))
    bkeys = [
        {"id": "numbers", "label": "123", "role": "page", "style": "function", "weight": num_w, "swipes": {}},
        {"id": "globe", "label": "🌐", "role": "globe", "style": "function", "weight": 1, "swipes": {}, "symbol": "globe"},
        {"id": "language", "label": "가", "role": "page", "style": "function", "weight": 1, "swipes": {}},
        {"id": "space", "label": "", "role": "space", "style": "letter", "weight": sp_w, "swipes": {}},
        {"id": "period", "label": ".", "role": "character", "style": "function", "weight": 1,
         "swipes": {"up": unq(per.group(1)), "down": unq(per.group(2)), "left": unq(per.group(3))}},
        {"id": "enter", "label": "⏎", "role": "enter", "style": "accent", "weight": ent_w, "swipes": {}, "symbol": "return"},
    ]
    return [{"weight": 1, "inset": 0, "keys": row1},
            {"weight": 1, "inset": inset2, "keys": letters(row2_src)},
            {"weight": 1, "inset": 0, "keys": row3},
            {"weight": BOTTOM_W, "inset": 0, "keys": bkeys}]

def parse_numbers():
    b = body(r"public static func numbers\(letters")
    rows = []
    for row_src in re.findall(r"KeyRow\(\[(pad\(.*?)\]\)", b, re.S):
        keys = []
        for tap, left, right, down in re.findall(r'pad\(("[^"]*"), left: ("[^"]*"), right: ("[^"]*")(?:, down: ("[^"]*"))?\)', row_src):
            sw = {"left": unq(left), "right": unq(right)}
            if down:
                sw["down"] = unq(down)
            keys.append({"id": "n" + unq(tap), "label": unq(tap), "role": "character", "style": "letter", "weight": 1, "swipes": sw})
        keys.append(function_column[int(re.search(r"functionColumn\[(\d)\]", row_src).group(1))])
        rows.append({"weight": 1, "inset": 0, "keys": keys})
    bottom = re.search(r"KeyRow\(\[(.*?)\], weight: bottomRowWeight\)", b, re.S).group(1)
    sp_w = float(re.search(r"space\(([0-9.]+)\)", bottom).group(1))
    rows.append({"weight": BOTTOM_W, "inset": 0, "keys": [
        {"id": "letters", "label": "가", "role": "page", "style": "function", "weight": 1, "swipes": {}},
        {"id": "globe", "label": "🌐", "role": "globe", "style": "function", "weight": 1, "swipes": {}, "symbol": "globe"},
        {"id": "symbols", "label": "기호", "role": "page", "style": "function", "weight": 1, "swipes": {}},
        {"id": "space", "label": "", "role": "space", "style": "letter", "weight": sp_w, "swipes": {}},
        {"id": "settings", "label": "설정", "role": "settings", "style": "function", "weight": 1, "swipes": {}, "symbol": "gearshape"},
        {"id": "enter", "label": "⏎", "role": "enter", "style": "accent", "weight": 1, "swipes": {}, "symbol": "return"},
    ]})
    # 아래 줄의 키 순서가 코드와 같은지 확인
    order = re.findall(r'lettersKey|globe|Key\(id: "(symbols|settings)"|space\(|enter', bottom)
    return rows

for fc in function_column:
    if fc["id"] == "backspace":
        fc["symbol"] = "delete.left"

pages = {"hangul": parse_hangul(), "english": parse_english(), "numbers": parse_numbers()}
json.dump(pages, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for name, rows in pages.items():
    print("==", name)
    for r in rows:
        print(f"  [w={r['weight']} inset={r['inset']}]", " | ".join(
            f"{k['label'] or '␣'}({k['weight']})" + ("{" + ",".join(f"{d[0]}:{v}" for d, v in k['swipes'].items()) + "}" if k['swipes'] else "")
            + ("<" + ",".join(f"{a}:{v}" for a, v in k.get('bends', {}).items()) + ">" if k.get('bends') else "")
            + ("" if k.get("tap", 1) is not None else "[탭없음]")
            for k in r["keys"]))
