"""Unduh langit & tekstur foto Poly Haven (CC0) ke drone/tex/ph (tidak ikut git). python3 rinci/ambil.py"""
import json,subprocess,os,concurrent.futures as cf
T=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'tex','ph'); os.makedirs(T,exist_ok=True)
def g(u,o):
    o=os.path.join(T,o)
    if not os.path.exists(o): subprocess.run(['curl','-sf','--retry','3','-m','120','-A','claude-code','-o',o,u],check=True)
    return o
def job(n):
    f=json.load(open(g(f'https://api.polyhaven.com/files/{n}',n+'.json')))
    for m in ('Diffuse','nor_gl','Rough'): g(f[m]['2k']['jpg']['url'],f'{n}_{m}.jpg')
g('https://dl.polyhaven.org/file/ph-assets/HDRIs/extra/Tonemapped%20JPG/kloofendal_48d_partly_cloudy_puresky.jpg','langit.jpg')
with cf.ThreadPoolExecutor(5) as ex: list(ex.map(job,['asphalt_04','brushed_concrete','painted_plaster_wall','leafy_grass','clay_roof_tiles_02','palm_tree_bark','bark_brown_02','coast_sand_01','concrete_pavement_02']))
