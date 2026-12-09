from pathlib import Path
import re
root=Path(".")
readme=root/"README.md"
text=readme.read_text()
def read(name): return (root/"results"/name).read_text(errors="replace")
def extract_summary(s):
    for line in reversed(s.splitlines()):
        if "Tests run:" in line: return line.strip()
    return "Summary not found"
b=extract_summary(read("mvn-test-B.txt"))
f=extract_summary(read("mvn-test-final.txt"))
bug=read("checker-bug.txt")
clean=read("checker-clean.txt")
red=read("mvn-test-regression-red.txt")
for marker, value in {
"<!-- B-SUMMARY -->": b,
"<!-- C-COUNTEREXAMPLE -->": next((x.strip() for x in bug.splitlines() if "Shortest counterexample:" in x),"counterexample not found"),
"<!-- C-COUNT -->": next((x.strip() for x in bug.splitlines() if "Checked executions:" in x),"count not found"),
"<!-- C-VIOLATIONS -->": next((x.strip() for x in bug.splitlines() if "Invariant-violating executions:" in x),"violations not found"),
"<!-- D-RED -->": extract_summary(red),
"<!-- D-CLEAN -->": next((x.strip() for x in clean.splitlines() if "Checked executions:" in x),"clean checker count missing"),
"<!-- D-FINAL -->": f,
}.items():
    text=text.replace(marker,marker+"\n"+value)
readme.write_text(text)
