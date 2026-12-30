// v2.82 Auftragsbrett: die Zettel sind Licht, sie flackern ganz leicht und die Zeilen laufen
models/map_objects/ow/brett_licht
{
	nopicmip
	polygonOffset
	{
		map models/map_objects/ow/brett_licht
		blendFunc GL_ONE GL_ONE
		rgbGen wave noise 0.92 0.08 0 7
	}
	{
		map gfx/ow/holo_scan
		blendFunc GL_DST_COLOR GL_ONE
		rgbGen const ( 0.25 0.25 0.25 )
		tcMod scroll 0 0.12
	}
}
