"""Junta pagina.html + logo + fotos en un solo ../index.html listo para publicar."""
import base64,re,pathlib
d=pathlib.Path(__file__).parent
s=(d/'pagina.html').read_text()
logo=(d/'logo.svgfrag').read_text()
s=s.replace('%%LOGO%%',logo)
b={p.stem:'data:image/webp;base64,'+base64.b64encode(p.read_bytes()).decode() for p in (d/'img').glob('*.webp')}
s=s.replace('src="img/${c.img}.webp"','src="${FOTOS[c.img]}"')
s=re.sub(r'src="img/(\w+)\.webp"',lambda m:f'src="{b[m[1]]}"',s)
use=['onion','alitas','papas','hotdogs','sliders','banderillas','salsas']
s=s.replace("const $=i=>document","const FOTOS={"+','.join(f"{k}:'{b[k]}'" for k in use)+"};\nconst $=i=>document",1)
(d.parent/'index.html').write_text(s);print(len(s)//1024,'KB')
