// v2.68: Dejarik-Brett (Felder als Polygone, Figuren blau und gold)
gfx/ow/dej_feld
{
	cull	none
	{
		map $whiteimage
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}

gfx/ow/dej_blau
{
	{
		map $whiteimage
		rgbGen lightingDiffuse
	}
	{
		map $whiteimage
		blendFunc GL_DST_COLOR GL_ZERO
		rgbGen const ( 0.45 0.80 1.0 )
	}
	{
		map gfx/ow/holo_scan
		blendFunc GL_ONE GL_ONE
		rgbGen const ( 0.05 0.22 0.38 )
		tcGen environment
		tcMod scroll 0 0.3
	}
}

gfx/ow/dej_gold
{
	{
		map $whiteimage
		rgbGen lightingDiffuse
	}
	{
		map $whiteimage
		blendFunc GL_DST_COLOR GL_ZERO
		rgbGen const ( 1.0 0.72 0.35 )
	}
	{
		map gfx/ow/holo_scan
		blendFunc GL_ONE GL_ONE
		rgbGen const ( 0.36 0.18 0.03 )
		tcGen environment
		tcMod scroll 0 0.3
	}
}
