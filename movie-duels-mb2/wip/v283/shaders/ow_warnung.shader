// v2.80b (Joel 30.12.: "was ist das fuer ein haesslicher Rand bei der Black Star Prison"): Einschlag am Boden und Wachen im Funk. Licht statt Striche.
gfx/ow/warn_rand
{
	nopicmip
	cull none
	polygonOffset
	{
		clampmap gfx/ow/warn_rand
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
	}
}

gfx/ow/warn_kern
{
	nopicmip
	cull none
	polygonOffset
	{
		clampmap gfx/ow/warn_kern
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
	}
}

gfx/ow/wach_punkt
{
	nopicmip
	cull none
	{
		clampmap gfx/ow/wach_punkt
		blendFunc GL_ONE GL_ONE
		rgbGen entity
	}
}
