from pack import *
from pxr import Usd,UsdGeom,UsdShade,UsdUtils,Sdf,Gf,Vt
def make():
 a=Image.open('Research/1928wide.jpg').convert('RGB');rgb=np.asarray(a).copy();rgb[rgb.max(axis=2)<10]=[50,78,86];Image.fromarray(rgb).save('Flintridge.jpg',quality=94)
 s=Usd.Stage.CreateNew('Hill.usdc');UsdGeom.SetStageUpAxis(s,UsdGeom.Tokens.y);UsdGeom.SetStageMetersPerUnit(s,1)
 root=UsdGeom.Xform.Define(s,'/Hills');s.SetDefaultPrim(root.GetPrim())
 geo=UsdGeom.Mesh.Define(s,'/Hills/Land')
 pos=np.stack([(x-174.5)*19.75,old-old.min(),(y-212)*19.75],-1).reshape(-1,3)/10000
 i=(y*w+x)[:-1,:-1];indices=np.stack([i,i+w,i+1,i+w,i+w+1,i+1],-1).astype('i').ravel()
 geo.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(pos.astype('f')))
 geo.CreateExtentAttr([tuple(pos.min(0).tolist()),tuple(pos.max(0).tolist())]);geo.CreateSubdivisionSchemeAttr('none');geo.CreateDoubleSidedAttr(True)
 geo.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(indices));geo.CreateFaceVertexCountsAttr(Vt.IntArray.FromNumpy(np.full(len(indices)//3,3,'i')))
 uv=np.stack([(x+.5)/w,1-(y+.5)/h],-1).astype('f').reshape(-1,2)
 UsdGeom.PrimvarsAPI(geo.GetPrim()).CreatePrimvar('st',Sdf.ValueTypeNames.TexCoord2fArray,'vertex').Set(Vt.Vec2fArray.FromNumpy(uv))
 mat=UsdShade.Material.Define(s,'/Hills/Photo')
 def shader(name,kind):
  t=UsdShade.Shader.Define(s,'/Hills/Photo/'+name);t.CreateIdAttr(kind);return t
 V=Sdf.ValueTypeNames
 ps=shader('Shader','UsdPreviewSurface');ps.CreateInput('roughness',V.Float).Set(1.0)
 rd=shader('TexCoords','UsdPrimvarReader_float2');rd.CreateInput('varname',V.Token).Set('st')
 tex=shader('Aerial','UsdUVTexture');tex.CreateInput('file',V.Asset).Set(Sdf.AssetPath('./Flintridge.jpg'));tex.CreateInput('st',V.Float2).ConnectToSource(rd.CreateOutput('result',V.Float2))
 ps.CreateInput('diffuseColor',V.Color3f).ConnectToSource(tex.CreateOutput('rgb',V.Float3))
 mat.CreateSurfaceOutput().ConnectToSource(ps.CreateOutput('surface',V.Token));UsdShade.MaterialBindingAPI.Apply(geo.GetPrim()).Bind(mat)
 s.GetRootLayer().Save()
 assert UsdUtils.CreateNewUsdzPackage(Sdf.AssetPath('Hill.usdc'),'LCF-Tabletop.usdz')
 t=Usd.Stage.Open('LCF-Tabletop.usdz');assert len(UsdGeom.Mesh(t.GetPrimAtPath('/Hills/Land')).GetPointsAttr().Get())==148750
 print(t.GetPrimAtPath('/Hills/Photo/Aerial').GetAttribute('inputs:file').Get().resolvedPath)
make()
