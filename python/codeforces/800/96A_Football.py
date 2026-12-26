import re

if __name__ == '__main__':
    print("YES" if re.compile('0{7,}|1{7,}').search(input()) else "NO")