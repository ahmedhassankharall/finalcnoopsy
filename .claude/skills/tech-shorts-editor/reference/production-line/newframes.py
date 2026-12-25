# newframes.py NAME : finished times of the frames that were inserted into p/NAME_n (plus one old frame before and after each place)
import json,sys; S='/tmp/claude-0/s/400345259901/scratchpad/p/'; d=sys.argv[1]; F=lambda f:[(round(a*30),round(b*30)) for a,b in json.load(open(S+f+'/segs.json'))]
old={r for a,b in F(d) for r in range(a,b)}; order=[r for a,b in F(d+'_n') for r in range(a,b)]; new=[i for i,r in enumerate(order) if r not in old]; show=sorted({j for i in new for j in (i-1,i,i+1) if 0<=j<len(order)}); print(' '.join(f'{(k+.5)/30:.3f}' for k in show))
