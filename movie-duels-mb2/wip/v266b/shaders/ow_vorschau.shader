
gfx/ow/vorschau_blau
{
	{
		map $whiteimage
		blendFunc GL_DST_COLOR GL_ZERO
		rgbGen const ( 0.12 0.28 0.42 )
	}
	{
		map gfx/ow/holo_scan
		blendFunc GL_ONE GL_ONE
		rgbGen const ( 0.25 0.6 0.85 )
		tcGen environment
		tcMod scroll 0 0.35
	}
	{
		map gfx/ow/holo_scan
		blendFunc GL_ONE GL_ONE
		rgbGen wave sin 0.2 0.12 0 0.7
		tcMod scale 1 4
		tcMod scroll 0 -0.8
	}
}

gfx/ow/vorschau_rot
{
	{
		map $whiteimage
		blendFunc GL_DST_COLOR GL_ZERO
		rgbGen const ( 0.42 0.1 0.08 )
	}
	{
		map gfx/ow/holo_scan
		blendFunc GL_ONE GL_ONE
		rgbGen const ( 0.8 0.15 0.1 )
		tcGen environment
		tcMod scroll 0 0.35
	}
	{
		map gfx/ow/holo_scan
		blendFunc GL_ONE GL_ONE
		rgbGen const ( 0.3 0.05 0.03 )
		tcMod scale 1 4
		tcMod scroll 0 -0.8
	}
}
