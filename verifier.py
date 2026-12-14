# SPDX-License-Identifier: MIT
from xml.etree import ElementTree as ET
from math import isclose
actual={n.attrib['name'].strip('/'): {a.attrib['ref']+'.'+a.attrib['pin'] for a in n.findall('node')} for n in ET.parse('Point-de-panne.xml').findall('./nets/net')}
expected={
'A_PLUS': {'J5.1','J2.1'},'A_MOINS': {'J5.2','J2.2'},
'B_PLUS': {'J1.1','J3.1','F1.1'},'B_MOINS': {'J1.2','J3.2','J4.2','R3.2'},
'FUSED': {'F1.2','S1.1'},'L68': {'S1.2','R1.1'},'L33': {'S1.3','R2.1'},
'SH_HAUT': {'R1.2','R2.2','R3.1','J4.1'},
}
assert actual==expected, (actual,expected)
for charge in [33,68]:
 def m(p,c):
  i=6/(p+c+charge+.1)
  a=6-p*i
  b=i*(charge+.1)
  return a,b,i
 ca=m(1,8)
 pa=m(8.8,.2)
 assert isclose(ca[1],pa[1]) and ca[0]>pa[0]
 for p,c in [(1,.2),(1,8),(8.8,.2),(8.8,8)]:
  a,b,i=m(p,c)
  assert isclose((a-b)/i,c)
assert 10**2/(33*.95) < 3.2
print('8 réseaux / 21 broches vérifiés. Deux charges et quatre situations théoriques cohérents.')
