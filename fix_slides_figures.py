import glob, os

files = glob.glob('topics/*/slides_teach.tex') + glob.glob('topics/*/slides_problems.tex')

target = r"\begin{center}\includegraphics[width=0.7\textwidth]{#1}\par"
replacement = r"\begin{center}\includegraphics[width=0.7\textwidth,height=0.6\textheight,keepaspectratio]{#1}\par"

target_old = r"\begin{center}\includegraphics[width=\textwidth]{#1}\par"

for f in files:
    with open(f, 'r') as file:
        content = file.read()
    
    if target in content:
        content = content.replace(target, replacement)
        with open(f, 'w') as file:
            file.write(content)
            
print(f"Patched {len(files)} files.")
