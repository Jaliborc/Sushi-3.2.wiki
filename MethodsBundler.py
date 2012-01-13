import os
import re

# Constants
FOLDER = "/Users/Jaliborc/Applications/World of Warcraft/Interface/AddOns/Blitz_Options/Libs/Sushi-3.0/Classes"
MATCHES = (
	'Set',
	'Get',
	'Is',
	'Enable',
	'Has',
	'Fire',
	'Add'
)

# The Brains
start = open('Class-Intro.md', 'r')
result = open('Class-Reference.md', 'w')
result.write(start.read() + '\n')
start.close()

for entry in os.listdir(FOLDER):
	if entry[-4:] == '.lua':
		print('\nAnalyzing class: ' + entry + '\n')
		result.write('\n### ' + entry[:-4] + '\n')
		
		f = open(FOLDER + '/' + entry, 'r')
		content = f.read()
		f.close()
		
		for method, arguments in re.findall('function [^:]+:([^\(]+)\(([^\)]*)', content):
			for prefix in MATCHES:
				if method[:len(prefix)] == prefix:
					print('	' + method)
					result.write('* ' + method + ' _(' + arguments + ')_\n')
					break
					
result.close()