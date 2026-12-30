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
sz('flug',P%(400-60,-300,180)+'ow_rkam 130 4 90\now_tm ow_rd_a 120 0\nwait 60\n','ow_ragdoll wirf 520 420\n'+bild('a',30,5))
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
