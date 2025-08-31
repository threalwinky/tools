#!/usr/bin/env python3
import requests
import sys

#==================================#
#              Config              #
#==================================#

URL_LOCAL  = "http://127.0.0.1:5000"
URL_REMOTE = "http://example.com"

if len(sys.argv) > 1 and sys.argv[1].lower() == "remote":
    MODE = "remote"
    URL  = URL_REMOTE
else:
    MODE = "local"
    URL  = URL_LOCAL

session = requests.Session()

#==================================#
#            Solve Flow            #
#==================================#

def foo():
    pass

def bar():
    pass

#==================================#
#               Main               #
#==================================#

if __name__ == "__main__":
    print(f"[*] Running in {MODE.upper()} mode → {URL}")
    foo()
    bar()