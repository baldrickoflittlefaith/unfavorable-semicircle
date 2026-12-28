"""python -B targets.py WORK/cages.json WORK/targets.json"""
import sys, json; from match import target
json.dump({"rod": target(30, 1, 1), "open box": target(33, 2)}, open(sys.argv[2], "w"))
