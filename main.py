import os
parts = []
parts.append("47 messages over a $12 decision. ")
parts.append("I am paying the $12 ")
parts.append("and buying us all some silence.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
