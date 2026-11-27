import sys
import base64
import urllib.parse

# Script to decode common obfuscation techniques
if len(sys.argv) < 3:
    print("Usage: python3 decoder.py <type> <string>")
    print("Types: base64, url, hex")
    sys.exit(1)

d_type = sys.argv[1]
data = sys.argv[2]

try:
    if d_type == "base64":
        # Add padding if needed
        data += "=" * (-len(data) % 4)
        print("Decoded: " + base64.b64decode(data).decode('utf-8'))
    elif d_type == "url":
        print("Decoded: " + urllib.parse.unquote(data))
    elif d_type == "hex":
        print("Decoded: " + bytes.fromhex(data).decode('utf-8'))
    else:
        print("Unknown type.")
except Exception as e:
    print("Error decoding: " + str(e))
