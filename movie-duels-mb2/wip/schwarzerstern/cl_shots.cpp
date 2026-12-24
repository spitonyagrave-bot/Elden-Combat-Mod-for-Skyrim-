// test tool: "shots FILE" renders map views with the real renderer, "walk FILE" floods the walkable floor
#include "../server/exe_headers.h"
#include "client.h"
#include <vector>
#include <map>
#include <tuple>
#include <string>
#include <math.h>
extern int CM_NumInlineModels(void); extern void SV_ClearWorld(void);
void CL_Shots_f(void)
{
	char *buf = NULL; char map[64]; qhandle_t mh[512]; float off[512][3]; bool hide[512];
	if (FS_ReadFile(Cmd_Argv(1), (void**)&buf) <= 0) { Com_Printf("no file\n"); return; }
	COM_BeginParseSession(); CL_StartHunkUsers();
	Q_strncpyz(map, "", sizeof map);
	const char *p = buf; int cs; Q_strncpyz(map, COM_Parse(&p), sizeof map);
	CM_LoadMap(va("maps/%s.bsp", map), qfalse, &cs, qfalse);
	SV_ClearWorld();
	re.BeginRegistration(&cls.glconfig);
	re.LoadWorld(va("maps/%s.bsp", map));
	const int n = CM_NumInlineModels();
	for (int i = 1; i < n && i < 512; i++) { mh[i] = re.RegisterModel(va("*%d", i)); VectorClear(off[i]); hide[i] = false; }
	re.EndRegistration();
	for (int i = 0; i < 64; i++) re.SetLightStyle(i, -1);
	int time = 1000, serial = 0; int lastw = 0;
	while (1) {
		const char *t = COM_Parse(&p);
		if (!t[0]) break;
		if (!Q_stricmp(t, "style")) { int s = atoi(COM_Parse(&p)); byte c[4]; for (int i = 0; i < 3; i++) c[i] = atoi(COM_Parse(&p)); c[3] = 255; re.SetLightStyle(s, *(int*)c); continue; }
		if (!Q_stricmp(t, "time")) { time = atoi(COM_Parse(&p)); continue; }
		if (!Q_stricmp(t, "model")) { int m = atoi(COM_Parse(&p)); for (int i = 0; i < 3; i++) off[m][i] = atof(COM_Parse(&p)); continue; }
		if (!Q_stricmp(t, "hide")) { hide[atoi(COM_Parse(&p))] = true; continue; }
		if (!Q_stricmp(t, "show")) { hide[atoi(COM_Parse(&p))] = false; continue; }
		if (!Q_stricmp(t, "cmd")) { char c[256]; Q_strncpyz(c, COM_Parse(&p), sizeof c); Cmd_ExecuteString(c); continue; }
		char name[64]; Q_strncpyz(name, t, sizeof name);
		refdef_t rd; memset(&rd, 0, sizeof rd); vec3_t ang = {0,0,0};
		for (int i = 0; i < 3; i++) rd.vieworg[i] = atof(COM_Parse(&p));
		ang[0] = atof(COM_Parse(&p)); ang[1] = atof(COM_Parse(&p)); float fov = atof(COM_Parse(&p));
		rd.width = cls.glconfig.vidWidth; rd.height = cls.glconfig.vidHeight;
		rd.fov_x = fov; rd.fov_y = 2 * atan(tan(fov * M_PI / 360) * rd.height / rd.width) * 180 / M_PI;
		AnglesToAxis(ang, rd.viewaxis); rd.time = time;
		for (int pass = 0; pass < 2; pass++) {
			re.BeginFrame(STEREO_CENTER);
			re.ClearScene();
			for (int i = 1; i < n && i < 512; i++) if (!hide[i]) {
				refEntity_t e; memset(&e, 0, sizeof e); e.reType = RT_MODEL; e.hModel = mh[i];
				VectorCopy(off[i], e.origin); VectorCopy(off[i], e.lightingOrigin); VectorCopy(off[i], e.oldorigin);
				e.axis[0][0] = e.axis[1][1] = e.axis[2][2] = 1; e.shaderRGBA[0] = e.shaderRGBA[1] = e.shaderRGBA[2] = e.shaderRGBA[3] = 255;
				re.AddRefEntityToScene(&e);
			}
			re.RenderScene(&rd);
			if (pass) Cmd_ExecuteString(va("screenshot %s", name));
			int a, b; re.EndFrame(&a, &b);
			lastw = b;
		}
		Com_Printf("shot %s cluster %d ms %d\n", name, CM_LeafCluster(CM_PointLeafnum(rd.vieworg)), lastw);
		serial++;
	}
	Com_Printf("shots done %d\n", serial);
	Cbuf_AddText("quit\n");
}
// walk FILE: map, start x y z; doors are ignored (world only). Writes walk.txt with all reached floor cells
void CL_Walk_f(void)
{
	char *buf = NULL; char map[64]; int cs;
	if (FS_ReadFile(Cmd_Argv(1), (void**)&buf) <= 0) return;
	COM_BeginParseSession(); const char *p = buf; Q_strncpyz(map, COM_Parse(&p), sizeof map);
	CM_LoadMap(va("maps/%s.bsp", map), qfalse, &cs, qfalse);
	vec3_t mins = {-15,-15,-24}, maxs = {15,15,40}, duck = {15,15,16};
	const int mask = CONTENTS_SOLID | CONTENTS_PLAYERCLIP | CONTENTS_TERRAIN;
	const bool crouch = atoi(COM_Parse(&p)) != 0; float *mx = crouch ? duck : maxs;
	std::map<std::tuple<int,int,int>, int> seen; std::vector<std::vector<float> > q;
	while (1) { const char *t = COM_Parse(&p); if (!t[0]) break; float x = atof(t), y = atof(COM_Parse(&p)), z = atof(COM_Parse(&p));
		trace_t tr; vec3_t a = {x,y,z}, b = {x,y,z-400}; CM_BoxTrace(&tr, a, b, mins, mx, 0, mask);
		if (tr.startsolid) { Com_Printf("start solid %f %f %f\n", x, y, z); continue; }
		q.push_back(std::vector<float>(tr.endpos, tr.endpos + 3)); }
	const float G = 24;
	for (size_t i = 0; i < q.size(); i++) {
		for (int d = 0; d < 4; d++) {
			vec3_t a, b, c; VectorSet(a, q[i][0], q[i][1], q[i][2]); trace_t tr;
			VectorCopy(a, b); b[2] += 18; CM_BoxTrace(&tr, a, b, mins, mx, 0, mask); VectorCopy(tr.endpos, a);
			VectorCopy(a, b); b[0] += d == 0 ? G : d == 1 ? -G : 0; b[1] += d == 2 ? G : d == 3 ? -G : 0;
			CM_BoxTrace(&tr, a, b, mins, mx, 0, mask); if (tr.fraction < 1) continue;
			VectorCopy(b, c); c[2] -= 18 + 40; CM_BoxTrace(&tr, b, c, mins, mx, 0, mask);
			if (tr.startsolid || tr.fraction == 1 || tr.plane.normal[2] < 0.7f) continue;
			std::tuple<int,int,int> k((int)floorf(tr.endpos[0]/G+.5f), (int)floorf(tr.endpos[1]/G+.5f), (int)floorf(tr.endpos[2]/24));
			if (seen.count(k)) continue; seen[k] = 1;
			q.push_back(std::vector<float>(tr.endpos, tr.endpos + 3));
		}
		if (q.size() > 200000) break;
	}
	std::string o; for (auto &v : q) o += va("%d %d %d\n", (int)v[0], (int)v[1], (int)v[2]);
	FS_WriteFile("walk.txt", o.c_str(), o.size());
	Com_Printf("walk cells %d\n", (int)q.size()); Cbuf_AddText("quit\n");
}
