// v2.75: Muendungsfeuer in der Gasfarbe, realistische Schwertspur (Bilder: Key's Lightsaber Trail Effects 3.0, Austin Renner)

gfx/ow/gas_vorn
{
	nopicmip
	cull	twosided
	{
		clampmap gfx/ow/gas_vorn
		blendFunc GL_ONE GL_ONE
		glow
		rgbGen vertex
	}
}

gfx/ow/gas_seite
{
	nopicmip
	cull	twosided
	{
		clampmap gfx/ow/gas_seite
		blendFunc GL_ONE GL_ONE
		glow
		rgbGen vertex
	}
}

gfx/ow/schwertspur
{
	nopicmip
	cull	twosided
	{
		clampmap gfx/ow/spur_schein
		blendFunc GL_ONE GL_ONE
		glow
		rgbGen vertex
	}
	{
		clampmap gfx/ow/spur_kern
		blendFunc GL_ONE GL_ONE
		rgbGen identity
	}
}

gfx/ow/schwertspur_schwarz
{
	nopicmip
	cull	twosided
	{
		clampmap gfx/ow/spur_schwarz
		blendFunc GL_DST_COLOR GL_ZERO
		rgbGen identity
	}
}
