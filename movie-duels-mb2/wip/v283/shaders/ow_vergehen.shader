// v2.80b Geister vergehen: wie gfx/ow/holo und gfx/ow/geist_rot, aber die Helligkeit kommt vom Spiel (rgbGen entity), eins bis null.
gfx/ow/geist_weg
{
	cull none
	deformVertexes wave 30 sin 0 1.2 0 1.1
	{
		map gfx/ow/holo_scan
		blendFunc GL_ONE GL_ONE
		rgbGen entity
		tcGen environment
		tcMod scroll 0 1.2
	}
}
