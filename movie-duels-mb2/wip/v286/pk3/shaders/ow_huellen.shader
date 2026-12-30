// v2.81 Unter dem Tempel: Masken und Saum der Huellen, der Faden
models/ow/schrein/l_rot
{
	cull none
	{
		map $whiteimage
		rgbGen const ( 1 .16 .06 )
		glow
	}
}
models/ow/schrein/m_blutstoff
{
	{
		map models/ow/schrein/m_blutstoff
		rgbGen lightingDiffuse
	}
	{
		map models/ow/schrein/m_blutstoff
		blendFunc GL_ONE GL_ONE
		rgbGen const ( .16 .15 .15 )
	}
}
models/ow/schrein/m_bronze
{
	{
		map models/ow/schrein/m_bronze
		rgbGen lightingDiffuse
	}
	{
		map models/ow/schrein/m_bronze
		blendFunc GL_ONE GL_ONE
		rgbGen const ( .16 .15 .15 )
	}
}
models/ow/schrein/m_dunkel
{
	{
		map models/ow/schrein/m_dunkel
		rgbGen lightingDiffuse
	}
	{
		map models/ow/schrein/m_dunkel
		blendFunc GL_ONE GL_ONE
		rgbGen const ( .16 .15 .15 )
	}
}
models/ow/schrein/m_gold
{
	{
		map models/ow/schrein/m_gold
		rgbGen lightingDiffuse
	}
	{
		map models/ow/schrein/m_gold
		blendFunc GL_ONE GL_ONE
		rgbGen const ( .16 .15 .15 )
	}
}
models/ow/schrein/m_knochen
{
	{
		map models/ow/schrein/m_knochen
		rgbGen lightingDiffuse
	}
	{
		map models/ow/schrein/m_knochen
		blendFunc GL_ONE GL_ONE
		rgbGen const ( .16 .15 .15 )
	}
}
models/ow/schrein/m_nacht
{
	{
		map models/ow/schrein/m_nacht
		rgbGen lightingDiffuse
	}
	{
		map models/ow/schrein/m_nacht
		blendFunc GL_ONE GL_ONE
		rgbGen const ( .16 .15 .15 )
	}
}
models/ow/schrein/m_rost
{
	{
		map models/ow/schrein/m_rost
		rgbGen lightingDiffuse
	}
	{
		map models/ow/schrein/m_rost
		blendFunc GL_ONE GL_ONE
		rgbGen const ( .16 .15 .15 )
	}
}
models/ow/schrein/m_schwarz
{
	{
		map models/ow/schrein/m_schwarz
		rgbGen lightingDiffuse
	}
	{
		map models/ow/schrein/m_schwarz
		blendFunc GL_ONE GL_ONE
		rgbGen const ( .16 .15 .15 )
	}
}
gfx/ow/huelle_rand
{
	{
		map gfx/ow/huelle_rand
		blendFunc GL_ONE GL_ONE
		tcGen environment
		rgbGen wave sin .34 .12 0 .31
	}
}
gfx/ow/faden_rot
{
	cull none
	nopicmip
	{
		map gfx/ow/faden_rot
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
		tcMod scroll 0 -1.1
		glow
	}
	{
		map gfx/ow/faden_rot
		blendFunc GL_ONE GL_ONE
		rgbGen vertex
		tcMod scale 1 2
		tcMod scroll 0 -2.3
	}
}
