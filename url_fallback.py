import re
import sys

URL_RE = re.compile(r"(https?|ftp)://[-A-Za-z0-9+&@#/%?=~_|!:,.;]*[-A-Za-z0-9+&@#/%=~_|]|www\.[-A-Za-z0-9+&@#/%?=~_|!:,.;]*[-A-Za-z0-9+&@#/%=~_|]")

def find_urls(text):
    return URL_RE.findall(text)

def main():
    data = sys.stdin.read()
    # finditer to get entire match (groups produce partials in findall)
    for m in URL_RE.finditer(data):
        print('URL:', m.group(0))

if __name__ == '__main__':
    main()
