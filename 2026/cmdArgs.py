import sys

def testFileOrDefault(default):
	if len(sys.argv) >= 2:
		return sys.argv[1]
	
	return default	
