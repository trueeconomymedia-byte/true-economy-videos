import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import drafts as d
names={"A":"A","B":"B_","C":"C_","D":"D_","E":"E_","F":"F_","R":"Rr","S":"Ss","T":"Tt","U":"U_","V":"Vv","W":"Ww","X":"Xx","Y":"Yy","Z":"Zz","J":"J","K":"K","L":"LL","M":"M"}
for L in sys.argv[1]:
    if hasattr(d,names[L]): getattr(d,names[L])(); print("built",L)
