// v2.67: Kerzenflamme und Holocron
models/map_objects/ow/flamme
{
	cull	twosided
	{
		map models/map_objects/ow/flamme.tga
		blendFunc GL_ONE GL_ONE
		rgbGen wave noise 0.75 0.25 0 3
	}
}

models/map_objects/ow/holocron
{
	{
		map models/map_objects/ow/holocron.tga
		rgbGen lightingDiffuse
	}
	{
		map models/map_objects/ow/holocron.tga
		blendFunc GL_ONE GL_ONE
		rgbGen wave sin 0.45 0.2 0 0.35
	}
}
