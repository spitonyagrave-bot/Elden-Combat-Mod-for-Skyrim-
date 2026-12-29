// v2.79 what sits on barrel and rail (tools/aufsatz.py)
models/ow/aufsatz/metall
{
	cull disable
	{
		map models/ow/aufsatz/metall.tga
		rgbGen lightingDiffuse
	}
	{
		map models/ow/aufsatz/metall.tga
		blendFunc GL_SRC_ALPHA GL_ONE
		rgbGen lightingDiffuse
		alphaGen lightingSpecular
	}
}

models/ow/aufsatz/punkt
{
	cull disable
	{
		map $whiteimage
		rgbGen const ( 1.0 0.16 0.1 )
	}
}
