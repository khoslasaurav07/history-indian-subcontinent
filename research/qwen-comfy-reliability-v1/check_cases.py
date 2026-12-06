from pathlib import Path
import copy
import json

BASE = Path(__file__).resolve().parents[2] / "production/generated/qwen-comfy-reliability-v1"

def run(fn_d, fn_e, fn_f):
    tests = []
    def equal(label, fn, arg, expected):
        try:
            actual = fn(arg)
            ok = actual == expected
            detail = "" if ok else repr(actual)
        except Exception as exc:
            ok, detail = False, repr(exc)
        tests.append((label, ok, detail))

    images = lambda entries: {"images": entries}
    for label, arg, expected in [
        ("D empty", {}, []),
        ("D file order", {"outputs":{"9":images([{"filename":"z.png"},{"filename":"a.png"}])}}, ["z.png","a.png"]),
        ("D nonadjacent/case", {"outputs":{"1":images([{"filename":"a"},{"filename":"A"}]),"2":images([{"filename":"a"}])}}, ["a","A"]),
        ("D malformed entry", {"outputs":{"1":images([None,"x",{},{"filename":7},{"filename":""},{"filename":"ok"}])}}, ["ok"]),
        ("D malformed node", {"outputs":{"1":"invalid","2":{}, "3":images([{"filename":"ok"}])}}, ["ok"])]:
        equal(label,fn_d,arg,expected)

    graph={"a":{"class_type":"KSampler","inputs":{"seed":8,"steps":40,"model":["b",0]}},
           "b":{"class_type":"Other","inputs":{"items":[3]}}}
    def patch(values):
        g=copy.deepcopy(graph)
        try:
            result=fn_e(g,*values)
        except ValueError:
            return "rejected" if g==graph else "modified input"
        target=copy.deepcopy(graph)
        target["a"]["inputs"].update(seed=values[1],steps=values[2])
        correct=result==target and g==graph
        result["b"]["inputs"]["items"].append(9)
        result["a"]["inputs"]["model"].append(77)
        return "accepted" if correct and g==graph else "modified input or incorrect result"
    for label, values, expected in [
        ("E valid/minimum/independent copy",("a",0,1),"accepted"),
        ("E maximum",("a",2**64-1,100),"accepted"),
        ("E missing",("unknown",1,2),"rejected"),("E wrong node",("b",1,2),"rejected"),
        ("E seed bool",("a",True,2),"rejected"),("E steps bool",("a",0,True),"rejected"),
        ("E negative seed",("a",-1,4),"rejected"),("E oversized seed",("a",2**64,4),"rejected"),
        ("E zero steps",("a",1,0),"rejected"),("E oversized steps",("a",1,101),"rejected"),
        ("E float steps",("a",1,1.5),"rejected")]:
        equal(label,patch,values,expected)

    for label,arg,expected in [
        ("F empty",{},[]),
        ("F sorted",{"z":{"inputs":{"k":["ghost",0],"a":["x",1]}},"a":{"inputs":{"p":["x",2]}}},[("a","p","x"),("z","a","x"),("z","k","ghost")]),
        ("F existing source",{"a":{"inputs":{"p":["b",999]}},"b":{}},[]),
        ("F ignore literals",{"a":{"inputs":{"a":("x",0),"b":"x","c":["x"],"d":["x",0,1],"e":[1,0]}}},[]),
        ("F invalid indices",{"a":{"inputs":{"a":["x",True],"b":["x",-1],"c":["x",0.0]}}},[])]:
        equal(label,fn_f,arg,expected)
    return tests
