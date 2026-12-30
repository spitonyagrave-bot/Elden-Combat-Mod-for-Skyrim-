// Neue Machtkraefte. Licht = GL_ONE GL_ONE (Farbe kommt vom Spiel), Rauch und Schatten = Deckkraft.
gfx/ow_macht/rauch
{
	nopicmip
	cull none
	{
		clampmap gfx/ow_macht/rauch
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}

gfx/ow_macht/staub
{
	nopicmip
	cull none
	{
		clampmap gfx/ow_macht/staub
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}

gfx/ow_macht/funke
{
	nopicmip
	cull none
	{
		clampmap gfx/ow_macht/funke
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
	}
}

gfx/ow_macht/schein
{
	nopicmip
	cull none
	{
		clampmap gfx/ow_macht/schein
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
	}
}

gfx/ow_macht/blitz
{
	nopicmip
	cull none
	{
		clampmap gfx/ow_macht/blitz
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
	}
}

gfx/ow_macht/band
{
	nopicmip
	cull none
	{
		clampmap gfx/ow_macht/band
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
	}
}

gfx/ow_macht/saeule
{
	nopicmip
	cull none
	{
		clampmap gfx/ow_macht/saeule
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
	}
}

gfx/ow_macht/huelle
{
	nopicmip
	cull none
	{
		map gfx/ow_macht/huelle
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
		tcMod scroll 0.35 0.12
	}
}

gfx/ow_macht/schatten
{
	nopicmip
	cull none
	polygonOffset
	{
		clampmap gfx/ow_macht/schatten
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}

gfx/ow_macht/feldtief
{
	nopicmip
	cull none
	polygonOffset
	{
		clampmap gfx/ow_macht/feldtief
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}

gfx/ow_macht/ring
{
	nopicmip
	cull none
	polygonOffset
	{
		clampmap gfx/ow_macht/ring
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
	}
}

gfx/ow_macht/feld
{
	nopicmip
	cull none
	polygonOffset
	{
		clampmap gfx/ow_macht/feld
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
	}
}

gfx/ow_macht/gold
{
	nopicmip
	cull none
	polygonOffset
	{
		clampmap gfx/ow_macht/gold
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
	}
}

gfx/ow_macht/haut_krank
{
	nopicmip
	cull none
	{
		map gfx/ow_macht/adern
		blendFunc GL_ONE GL_ONE
		rgbGen entity
		tcMod scale 1.6 1.6
		tcMod scroll 0.02 0.05
	}
}

gfx/ow_macht/haut_gold
{
	nopicmip
	cull none
	{
		map gfx/ow_macht/schimmer
		blendFunc GL_ONE GL_ONE
		rgbGen entity
		tcGen environment
		tcMod scroll 0.1 0.25
	}
}

gfx/ow_macht/haut_echo
{
	nopicmip
	cull none
	deformVertexes wave 40 sin 0 1.6 0 1.7
	{
		map gfx/ow_macht/schimmer
		blendFunc GL_ONE GL_ONE
		rgbGen entity
		tcGen environment
		tcMod scroll 0.05 0.6
	}
}

gfx/ow_macht/i_schrei
{
	nopicmip
	cull none
	nomipmaps
	{
		clampmap gfx/ow_macht/i_schrei.tga
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}

gfx/ow_macht/i_sturm
{
	nopicmip
	cull none
	nomipmaps
	{
		clampmap gfx/ow_macht/i_sturm.tga
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}

gfx/ow_macht/i_mahl
{
	nopicmip
	cull none
	nomipmaps
	{
		clampmap gfx/ow_macht/i_mahl.tga
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}

gfx/ow_macht/i_feld
{
	nopicmip
	cull none
	nomipmaps
	{
		clampmap gfx/ow_macht/i_feld.tga
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}

gfx/ow_macht/i_qual
{
	nopicmip
	cull none
	nomipmaps
	{
		clampmap gfx/ow_macht/i_qual.tga
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}

gfx/ow_macht/i_seuche
{
	nopicmip
	cull none
	nomipmaps
	{
		clampmap gfx/ow_macht/i_seuche.tga
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}

gfx/ow_macht/i_medit
{
	nopicmip
	cull none
	nomipmaps
	{
		clampmap gfx/ow_macht/i_medit.tga
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}

gfx/ow_macht/i_tuta
{
	nopicmip
	cull none
	nomipmaps
	{
		clampmap gfx/ow_macht/i_tuta.tga
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}
}
