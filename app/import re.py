import re


data = "#update@accounts>>balances(checking, 100)"

pattern = re.compile(
    r"^#(?P<role>\w+)"          # role after #
    r"@(?P<recipient>\w+)"      # recipient after @
    r">>(?P<target>\w+)"        # target after >>
    r"\((?P<args>.+)\)$"        # payload inside ()
)

match = pattern.match(data)
if match:
    role = match.group("role")
    recipient = match.group("recipient")
    target = match.group("target")
    args = match.group("args").split(",")
    payload = {"account": args[0].strip(), "amount": float(args[1])}
    print(f"role:  {role}")
    print(f"recipient:  {recipient}")
    print(f"target:  {target}")
    print(f"args:  {args}")
    print(f"payload:  {payload}")