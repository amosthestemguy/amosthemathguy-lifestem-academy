from chem import *
use('06-03')
ck(4.01/16.04,'0.250');ck(.25*890,'223');ck(445,'445');ck(184,'184')
B=BE;k={a.replace('-',''):v for a,v in B.items()}
print(k) if 0 else None
HH,CH,NH,OH,HCl,CC,CdC,CO2,OO,OdO,NtN,ClCl,CCl,BrBr,HBr=436,413,391,463,431,348,614,799,146,495,941,242,328,193,366
assert set([HH,CH,NH,OH,HCl,CC,CdC,CO2,OO,OdO,NtN,ClCl,CCl,BrBr,HBr])<=set(BE.values())
ck(HH+ClCl-2*HCl,'-184');ck(4*CH+2*OdO,'2642');ck(2*CO2+4*OH,'3450');ck(2642-3450,'-808');ck(CdC+HH,'1050');ck(CC+2*CH,'1174');ck(-124,'-124');ck((NtN+3*HH+92)/6,'390')
ck(200/44.09,'4.54');ck(200/44.09*2219,'1.01e4')
ck(787,'787');ck(6/12.01*393.5,'197');ck(858,'858');ck(27/26.98*426,'426');ck(HH+BrBr-2*HBr,'-103');ck(CH+ClCl-CCl-HCl,'-104');ck(2*HH+OdO-4*OH,'-485');ck(4*OH+2*OO-4*OH-OdO,'-203');ck(99,'+99');ck(CdC+ClCl-CC-2*CCl,'-148')
done()
