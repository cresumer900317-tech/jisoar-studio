# office-data 안의 글(회사 일·대화 내용·작업판)을 비운 사본을 만든다. 이름·자리·상태만 남긴다. 저장소 파일은 건드리지 않는다.
import json, re, sys, pathlib
for src in sys.argv[1:]:
    p = pathlib.Path(src)
    s = p.read_text(encoding='utf-8')
    m = re.search(r'(<script id="office-data" type="application/json">)(.*?)(</script>)', s, re.S)
    d = json.loads(m.group(2))
    keep = {"name", "host", "st", "label", "recent", "seat", "zone", "x", "y", "ago"}
    d["staff"] = [{k: (v if k in keep else "") for k, v in st.items()} for st in d["staff"]]
    d["needs"] = []
    d["board"] = []
    s = s[:m.start(2)] + json.dumps(d, ensure_ascii=False) + s[m.end(2):]
    out = p.with_name(p.stem + '_clean.html')
    out.write_text(s, encoding='utf-8')
    print(out, len(d["staff"]))
