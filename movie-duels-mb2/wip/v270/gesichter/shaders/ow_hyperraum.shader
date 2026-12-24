// Hyperraum vor der Cockpitscheibe. v2.70: "sort nearest". Mit "opaque" und "banner" malte der echte Himmel (skyParms) den Tunnel wieder zu
textures/ow_hyper/roehre
{
	qer_editorimage	textures/ow_hyper/grund
	surfaceparm	nomarks
	surfaceparm	nolightmap
	cull	disable
	sort	nearest
	nopicmip
	{
		map textures/ow_hyper/grund
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen identity
		alphaGen entity
		tcMod scroll 0.013 0.55
	}
	{
		map textures/ow_hyper/strahl
		blendFunc GL_ONE GL_ONE
		rgbGen entity
		tcMod scroll -0.021 0.9
	}
	{
		map textures/ow_hyper/faden
		blendFunc GL_ONE GL_ONE
		rgbGen entity
		tcMod scroll 0.03 1.9
	}
}

textures/ow_hyper/wirbelbild
{
	qer_editorimage	textures/ow_hyper/wirbel
	surfaceparm	nomarks
	surfaceparm	nolightmap
	cull	disable
	sort	nearest
	nopicmip
	{
		clampmap textures/ow_hyper/wirbel
		blendFunc GL_ONE GL_ONE
		rgbGen entity
		tcMod rotate 23
	}
	{
		clampmap textures/ow_hyper/wirbel
		blendFunc GL_ONE GL_ONE
		rgbGen entity
		tcMod stretch sin 1.25 0.08 0 0.31
		tcMod rotate -14
	}
}

textures/ow_hyper/kernbild
{
	qer_editorimage	textures/ow_hyper/kern
	surfaceparm	nomarks
	surfaceparm	nolightmap
	cull	disable
	sort	nearest
	nopicmip
	{
		clampmap textures/ow_hyper/kern
		blendFunc GL_ONE GL_ONE
		rgbGen entity
		tcMod stretch sin 1 0.07 0 1.7
	}
}
