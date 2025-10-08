from collections import Counter

hasierako_testua = """RIJ AZKKZHC PIKCE XT ACKCUXJHX SZX, E NZ PEJXKE, PXGIK XFDKXNEQE RIPI RIPQEHCK ET OENRCNPI AXNAX ZJ RKCHXKCI AX CJAXDXJAXJRCE
AX RTENX, E ACOXKXJRCE AXT RITEQIKERCIJCNPI OKXJHXDIDZTCNHE AX TE ACKXRRCIJ EJEKSZCNHE.
AZKKZHC OZX ZJ OERHIK AX DKCPXK IKAXJ XJ XT DEDXT AX TE RTENX IQKXKE XJ REHETZJVE XJ GZTCI AX 1936. DXKI AZKKZHC, RIPI IRZKKX RIJ
TEN DXKNIJETCAEAXN XJ TE MCNHIKCE, JI REVI AXT RCXTI. DXKNIJCOCREQE TE HKEACRCIJ KXvITZRCIJEKCE AX TE RTENX IQKXKE. NZ XJIKPX
DIDZTEKCAEA XJHKX TE RTENX HKEQEGEAIKE, KXOTXGEAE XJ XT XJHCXKKI PZTHCHZACJEKCI XJ QEKRXTIJE XT 22 AX JIvCXPQKX AX 1936,
PZXNHKE XNE CAXJHCOCRERCIJ. NZ PZXKHX OZX NCJ AZAE ZJ UITDX IQGXHCvI ET DKIRXNI KXvITZRCIJEKCI XJ PEKRME. NCJ AZKKZHC SZXAI PEN
TCQKX XT REPCJI DEKE SZX XT XNHETCJCNPI, RIJ TE RIPDTCRCAEA AXT UIQCXKJI AXT OKXJHX DIDZTEK V AX TE ACKXRRCIJ EJEKSZCNHE,
HXKPCJEKE XJ PEVI AX 1937 TE HEKXE AX TCSZCAEK TE KXvITZRCIJ, AXNPIKETCLEJAI E TE RTENX IQKXKE V OERCTCHEJAI RIJ XTTI XT DINHXKCIK
HKCZJOI OKEJSZCNHE."""

zerrenda={}
for i in hasierako_testua:
	if i.isalpha():
		if i in zerrenda:
			zerrenda[i]+=1
		else:
			zerrenda[i]=1

kont = Counter(l for l in hasierako_testua if l.isalpha())
zerrenda_ordenatua_frekuentziaz = kont.most_common()
print("Letrak agertzen diren frekuentzia: ")
print(zerrenda_ordenatua_frekuentziaz)
print("")
print("")
deszifratutako_testua = ''
for i in hasierako_testua:
	if i=='X':
		deszifratutako_testua +='E'
	elif i=='E':
		deszifratutako_testua +='A'
	elif i=='K':
		deszifratutako_testua +='R'
	elif i=='N':
		deszifratutako_testua +='S'
	elif i=='Z':
		deszifratutako_testua +='U'
	elif i=='T':
		deszifratutako_testua +='L'
	elif i=='J':
		deszifratutako_testua +='N'
	elif i=='P':
		deszifratutako_testua +='M'
	elif i=='I':
                deszifratutako_testua +='O'
	elif i=='D':
                deszifratutako_testua +='P'
	elif i=='C':
                deszifratutako_testua +='I'
	elif i=='R':
                deszifratutako_testua +='C'
	elif i=='H':
                deszifratutako_testua +='T'
	elif i=='Q':
                deszifratutako_testua +='B'
	elif i=='V':
                deszifratutako_testua +='Y'
	elif i=='A':
		deszifratutako_testua +='D'
	elif i=='O':
		deszifratutako_testua +='F'
	elif i=='S':
		deszifratutako_testua +='Q'
	elif i=='G':
		deszifratutako_testua +='J'
	elif i=='F':
		deszifratutako_testua +='S'
	elif i=='U':
		deszifratutako_testua +='G'
	elif i=='L':
		deszifratutako_testua +='Z'
	elif i=='M':
		deszifratutako_testua +='H'
	elif i=='v':
		deszifratutako_testua +='V'
	else:
		deszifratutako_testua+=i


print(deszifratutako_testua)
