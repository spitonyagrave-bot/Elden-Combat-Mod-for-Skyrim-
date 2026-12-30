# Testablaeufe fuer die Ragdolls: python3 szenen.py -> s_*.cfg
K=open('kopf.inc').read().rstrip()+'\n'
import os
if os.environ.get('ZEIGEN'): K=K.replace('zeigen 1','zeigen '+os.environ['ZEIGEN'])
def bild(n,anz,w): return ''.join('wait %d\nscreenshot %s%02d\n'%(w,n,i) for i in range(anz))
def sz(name,start,akt): open('s_%s.cfg'%name,'w').write(K+start+akt+'ow_ragdoll liste\nwait 5\nquit\n')
P='setviewpos %d %d 64 %d\nwait 20\n'
sz('wurf',P%(-300,0,180)+'ow_rkam 170 10 90\now_tm ow_rd_a 120 0\nwait 60\n','ow_ragdoll wirf 260 230\n'+bild('a',25,8)+'ow_ragdoll liste\n'+bild('b',15,20))
sz('tod',P%(-300,0,180)+'ow_rkam 150 10 60\now_tm ow_rd_b 150 0\nwait 60\n','ow_tleben 5\now_tschuss brust 30\n'+bild('a',20,7)+bild('b',5,30))
sz('treffer',P%(-300,0,180)+'ow_rkam 90 4 150\now_tm ow_rd_d 150 0\nwait 60\n',''.join('ow_tschuss %s 8\n'%w+bild(w[:2],6,6)+'wait 60\n' for w in('brust','arm','bauch','bein','kopf')))
sz('treffo',P%(-300,0,180)+'ow_ragdoll aus\now_rkam 90 4 150\now_tm ow_rd_d 150 0\nwait 60\n',''.join('ow_tschuss %s 8\n'%w+bild(w[:2],6,6)+'wait 60\n' for w in('brust','arm','bauch')))
sz('flug',P%(400-60,-300,180)+'ow_rkam 130 4 90\now_tm ow_rd_a 120 0\nwait 60\n','ow_ragdoll wirf 420 1000\n'+bild('a',30,5))
sz('griff',P%(-300,0,180)+'ow_rkam 200 6 0\now_tm ow_rd_d 150 0\nwait 60\n','ow_tgriff 1\n'+bild('a',18,20)+'ow_tgriff 0\n'+bild('b',12,12))
sz('grtot',P%(-300,0,180)+'ow_rkam 200 6 0\now_tm ow_rd_d 150 0\nwait 60\n','ow_tleben 5\now_tschuss brust 30\nwait 150\now_tgriff 1\n'+bild('a',18,20)+'ow_tgriff 0\n'+bild('b',7,12))
sz('kante',P%(240,0,0)+'ow_rkam 230 12 125\now_tm ow_rd_a 100 0\nwait 60\n','ow_ragdoll wirf 150 120\n'+bild('a',25,10)+'ow_ragdoll liste\n'+bild('b',15,25))
sz('ander',P%(-300,0,180)+'ow_rkam 260 10 90\now_tm ow_rd_c 300 5\now_tm ow_rd_b 240 0\now_tm ow_rd_a 90 0\nwait 60\n','ow_ragdoll wirf 400 200 1\n'+bild('a',25,8)+'ow_ragdoll liste\n'+bild('b',10,25))
sz('kopf',P%(-300,0,180)+'ow_rkam 150 10 -60\now_tm ow_rd_d 150 0\nwait 60\n','ow_tleben 5\now_tschuss kopf 30\n'+bild('a',20,7)+bild('b',5,30))
sz('treppe',P%(-500,150,90)+'ow_rkam 230 14 30\now_tm ow_rd_d 60 0\nwait 60\n','ow_ragdoll wirf 300 260\n'+bild('a',30,10))

V=''.join('ow_tm ow_rd_%s %d %d\n'%('abcd'[i%4],150+40*(i%3),-50+i*9) for i in range(12))
sz('viele',P%(-200,0,180)+'ow_rkam 330 18 30\n'+V+'wait 60\n','ow_ragdoll wirf 300 260 12\n'+bild('a',10,8)+'ow_ragdoll liste\n'+'ow_tleben 1\now_tschuss brust 30\n'+bild('b',8,30)+'ow_ragdoll liste\n')
sz('laden',P%(-300,0,180)+'ow_rkam 170 10 90\now_tm ow_rd_b 150 12\nwait 30\now_tleben 1\now_tschuss brust 30\nwait 200\nscreenshot a0\now_tm ow_rd_a 120 0\nwait 30\now_ragdoll wirf 260 500\nwait 30\nscreenshot a1\nsave rdtest\nwait 30\nscreenshot a2\nwait 60\nload rdtest\nwait 100\now_rkam 170 10 90\nwait 5\nscreenshot b0\nwait 100\nscreenshot b1\nwait 100\nscreenshot b2\n','')
sz('ich',P%(-300,0,180)+'wait 30\ngod\n','ow_tich\n'+bild('a',12,12))

# v2.88
G=P%(-300,0,180)
for w,t in(('schulter','arm'),('bein','bein'),('brust','brust'),('bauch','bauch')): sz('t_'+w,G+'ow_rkam 120 6 120\now_tm ow_rd_d 150 0\nwait 60\n','ow_tleben 500\now_tschuss %s 14\n'%t+bild('a',18,5)+bild('b',12,10))
sz('t_salve',G+'ow_rkam 140 6 120\now_tm ow_rd_b 150 0\nwait 60\n','ow_tleben 500\n'+''.join('ow_tschuss brust 14\n'+bild('a%d'%i,4,4) for i in range(5))+bild('b',10,12))
sz('blitz',G+'ow_rkam 130 6 120\now_tm ow_rd_a 150 0\nwait 60\n','ow_tleben 5000\now_tblitz 1\n'+bild('a',18,8)+'ow_tblitz 0\n'+bild('b',12,15))
sz('blitzk',G+'ow_rkam 130 6 120\now_tm ow_rd_a 150 0\nwait 60\n','ow_tleben 5000\now_tblitz 1\n'+bild('a',7,8)+'ow_tblitz 0\n'+bild('b',23,8))
sz('grnach',G+'ow_rkam 180 6 0\now_tm ow_rd_d 150 0\now_tm ow_rd_a 155 13\nwait 60\n','ow_tgriff 1\n'+bild('a',20,12)+bild('b',5,20)+'ow_tgriff 0\n'+bild('c',5,15))
sz('stoss',G+'ow_rkam 220 12 90\now_tm ow_rd_d 150 0\nwait 60\n','ow_tleben 5\now_tschuss brust 30\nwait 260\now_ragdoll liste\nscreenshot a0\now_tstoss 200 200\n'+bild('b',12,8)+'wait 220\now_ragdoll liste\nscreenshot c0\now_tstoss -250 200\n'+bild('d',12,8)+'wait 60\n')
sz('echt',G+'ow_rkam 0 0 0\ncg_thirdPerson 1\now_tm ow_rd_d 150 0\nwait 60\n','ow_tleben 5\now_tschuss brust 30\nwait 260\now_techt -20\nwait 5\n+force_grip\n'+'wait 20\nscreenshot a0\n'+''.join('wait 15\nscreenshot a%d\n'%(i+1) for i in range(9))+'ow_techt 60\n'+bild('b',5,15)+'-force_grip\nwait 150\now_techt -20\nwait 5\nforce_throw\n'+bild('c',6,8)+'wait 200\now_techt -20\nwait 5\nforce_pull\n'+bild('d',6,8))

# v2.89
B=G+'ow_rkam 0 0 0\ncg_thirdPerson 1\now_tm ow_rd_d 110 0\nwait 60\now_tleben 5000\n'
def zieh(p): return ''.join('ow_tschau %d %d\nwait 3\n'%x+('screenshot z%02d\n'%(i//3) if i%3==0 else '') for i,x in enumerate(p))
import math
sz('boden',G+'ow_tm ow_rd_d 110 0\nwait 60\now_tleben 5000\now_techt 0\nwait 5\n+force_grip\nwait 40\now_techt 0\ncg_thirdPerson 1\now_rkam 130 55 90 1\n',zieh([(min(38,i*1.6),180) for i in range(24)]+[(38,180+25*math.sin(i*.12)) for i in range(48)]+[(38+10*math.sin(i*.2),180) for i in range(24)]+[(max(-5,38-i*3),180) for i in range(24)])+'-force_grip\n'+bild('zz',4,20))
sz('bodent',G+'ow_tm ow_rd_d 110 0\nwait 60\now_tleben 5\now_tschuss brust 30\nwait 200\now_techt -20\nwait 5\n+force_grip\nwait 20\ncg_thirdPerson 1\now_rkam 130 55 90 1\n',zieh([(20,180) for i in range(10)]+[(36,180) for i in range(10)]+[(36,180+25*math.sin(i*.12)) for i in range(54)])+'-force_grip\n'+bild('zz',4,20))
sz('schwert',G+'ow_rkam 130 8 80\now_tm ow_rd_d 150 0\nwait 60\n','ow_tleben 5\now_tsaber 60 0\n'+bild('a',25,5)+bild('b',5,20))
sz('hand',G+'ow_rkam 120 8 60\now_tm ow_rd_d 150 0\nwait 60\n','ow_tleben 5\now_tsaber 60 14\n'+bild('a',25,12)+bild('b',5,20))
sz('schnitt',G+'ow_rkam 120 40 60\now_tm ow_rd_d 150 0\now_tm ow_rd_a 200 25\now_tm ow_rd_b 200 -25\nwait 60\n','ow_tleben 5\now_tsaber 60 0\nwait 60\nscreenshot a0\nwait 240\nscreenshot a1\now_tschnitt\nwait 30\nscreenshot a2\nwait 60\nscreenshot a3\n')
sz('klippe',P%(400-60,-300,180)+'ow_rkam 260 4 90\now_tm ow_rd_a 120 0\nwait 60\now_ragdoll fallchance 100\n','ow_ragdoll wirf 420 1000\n'+bild('a',25,5))
sz('bleiben',G+'ow_rkam 0 0 0\nset g_corpseRemovalTime 1\n'+''.join('ow_tm ow_rd_%s %d %d\n'%('abcd'[i%4],150+40*(i%3),-50+i*9) for i in range(10))+'wait 60\now_tleben 1\now_tschuss brust 30\nwait 150\now_tzahl\nsetviewpos 1500 0 64 0\nwait 700\now_tzahl\n','')
sz('schnitta',open('s_schnitt.cfg').read().split('ow_ragdoll zeigen 1\n')[1].replace('ow_ragdoll liste\nwait 5\nquit\n','').replace('ow_tschnitt','ow_tschnitt'),'')
s=open('s_schnitta.cfg').read(); open('s_schnitta.cfg','w').write(s.replace('zeigen 1','zeigen 9').replace('ow_tm ow_rd_d 150','set ow_rd_stehen 0\now_tm ow_rd_d 150',1))
