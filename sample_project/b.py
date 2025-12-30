#def another_unused():
#    pass
def used():
    print("hello")

def _internal():
    pass

#def unused():
#    pass

used()

def helper():
    print("helping")

from utils import helper

helper()
