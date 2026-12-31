import re


def analyze_utterance(data):
    pattern = re.compile(
        r"^#(?P<role>\w+)"          # role after #
        r"~(?P<recipient>\w+)"      # recipient after ~
        r">>(?P<target>\w+)"        # target after >>
        r"\((?P<args>.+)\)$"        # payload inside ()
    )

    match = pattern.match(data)
    # if match:
    #     role = match.group("role")
    #     recipient = match.group("recipient")
    #     target = match.group("target")
       
    #     args = [a.strip() for a in match.group("args").split(",")]

    #     # print(args[1].strip())
    #     payload = {"account": args[0].strip(), "amount": float(args[1])}
    #     print(f"Payload:  {payload}")
    #     print(f"role:  {role}")
    #     print(f"recipient:  {recipient}")
    #     print(f"target:  {target}")
    #     print(f"args:  {args}")

    if match:
        request = {
        'role' : match.group("role"),
        'recipient' : match.group("recipient"),
        'target' : match.group("target"),
        'args' : [a.strip() for a in match.group("args").split(",")]
        }

        payload = {"account": request['args'][0].strip(), "amount": float(request['args'][1])}
        print(f"found new way...{payload}")
        # print(f"payload:  {payload}")