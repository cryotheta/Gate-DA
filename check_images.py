import glob, os

files = glob.glob('topics/**/*.tex', recursive=True)
count = 0
for f in files:
    with open(f, 'r') as file:
        content = file.readlines()
    for line in content:
        if 'includegraphics' in line and ('slides' in f):
            if 'keepaspectratio' not in line:
                print(f"File: {f}, Line: {line.strip()}")
                count += 1
                
print(f"Total unpatched lines: {count}")
