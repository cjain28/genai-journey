import time, random
from google.genai import errors

def backOff(fn, retries=4):
        for i in range(retries):
                try:
                        return fn()
                except errors.ServerError:
                        time.sleep(2 ** i + random.random())
        raise RuntimeError("gave up")

class Busy(errors.ServerError):      # fake 503 so we do not call Google
    def __init__(self):
        pass

calls = {"n": 0}
def flaky():
    calls["n"] += 1
    print("call", calls["n"])
    if calls["n"] < 3:
        raise Busy()
    return "ok"

print(backOff(flaky))          # test 1: fails twice, then ok

def always_fails():
    raise Busy()

try:
    backOff(always_fails, retries=2)   # test 2: should give up
except RuntimeError as e:
    print("caught:", e)