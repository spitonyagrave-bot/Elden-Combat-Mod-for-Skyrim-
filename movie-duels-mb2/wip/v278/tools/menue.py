# v2.75: zwei neue Zeilen im Optionen-Menue neben "MB2 Combat" (Schwertklaenge, Schwertspur). menue.py ALT.pk3 NEU.pk3
import sys,zipfile
alt,neu=sys.argv[1:3]
def zeile(name,text,cvar,werte,y,hl,desc,trenn):
    z=f'''		itemDef 
		{{	
			name				{name}
			group				advanced_page2
			type				ITEM_TYPE_MULTI
			text				"{text}"
			cvar				"{cvar}"
			cvarFloatList		
			{{ 
{werte}
			}}
			rect				315 {y} 305 14
			textalign			ITEM_ALIGN_RIGHT
			textalignx			150
			textaligny			0
			font 				5
			textscale			0.14
			forecolor			1 1 1 0.9
			visible				0
			descText			"{desc}"
			action
			{{
				play			"sound/interface/button1.wav"
			}}
			mouseenter 
			{{ 
				show			highlight{hl}
			}}
			mouseexit 
			{{ 
				hide			highlight{hl}
			}} 
		}}

'''
    return z.replace('\n',trenn)
a=zipfile.ZipFile(alt); o=zipfile.ZipFile(neu,'w',zipfile.ZIP_DEFLATED)
for i in a.infolist():
    s=a.read(i).decode('latin-1')
    if i.filename.endswith('setup.menu'):
        t='\r\n' if '\r\n' in s else '\n'
        k=s.index('name				mb2animblend'); p=s.index('itemDef',k); p=s.rindex(t,0,p)+len(t) # vor dem naechsten Eintrag
        s=s[:p]+zeile('owklang','Saber Sounds:','ow_schwertklang','				"Default" 0\n				"Episode 2" 1\n				"Episode 5" 2',228,7,'Sounds of the whole lightsaber combat: blades, swings, blocks, bounces, hits. Works at once',t)\
            +zeile('owspur','Realistic Saber Trails:','ow_schwertspur','				@MENUS_OFF	0\n				@MENUS_ON 	1',396,19,"Saber trails by Key (Lightsaber Trail Effects). Off = trails of the game, for a direct comparison",t)+s[p:]
        assert s.count('{')==s.count('}')
    o.writestr(i.filename,s.encode('latin-1'))
o.close()
