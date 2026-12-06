"""Replaces the focused field's content in the mobile browser: tap the field first.
The text is inserted as is, so accents and symbols survive. "" empties the field.
Usage: python3 scripts/web/type.py "text"
       python3 scripts/web/type.py --env VAR_NAME   (types the value of that environment
       variable without ever printing or returning it to the caller, for secrets such as
       an access code: the agent names the variable, never the value)"""

import os
import sys

from browser import call

if sys.argv[1:2] == ["--env"]:
    name = sys.argv[2] if len(sys.argv) > 2 else ""
    value = os.environ.get(name)
    if not name:
        print("failed: usage: type.py --env VAR_NAME")
        sys.exit(1)
    if value is None:
        print(f"failed: environment variable {name} is not set")
        sys.exit(1)
    text = value
else:
    text = sys.argv[1]

r = call("type", text)
if r.get("error"):
    print("failed: " + r["error"])
elif not r.get("focused"):
    print("failed: no field has the focus, tap the field first")
else:
    print("typed: check it on the next screenshot")
