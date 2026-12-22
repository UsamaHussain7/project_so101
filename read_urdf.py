import sys
import xml.etree.ElementTree as ET

root = ET.parse(sys.argv[1]).getroot()
for j in root.findall("joint"):
    o, a, l = j.find("origin"), j.find("axis"), j.find("limit")
    print(j.get("name"), j.get("type"), j.find("parent").get("link"), "->", j.find("child").get("link"))
    print("   origin xyz", o.get("xyz") if o is not None else None,
          "rpy", o.get("rpy") if o is not None else None,
          "| axis", a.get("xyz") if a is not None else None,
          "| limit", (l.get("lower"), l.get("upper")) if l is not None else None)
