from pathlib import Path
import sys,re
sys.path.insert(0,str(Path(__file__).resolve().parent/'font-tools'))
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
assets=Path(__file__).resolve().parent.parent/'green-rock-site/dist/assets'
css=(assets/'fonts.css').read_text()
rules=[]
for face in re.findall(r'@font-face\s*\{[^}]+\}',css):
    filename=re.search(r'src:\s*url\(([^)]+)\)',face)[1]
    original=assets/filename
    for weight in (400,500,600,700):
        font=TTFont(original)
        axes={a.axisTag:(weight if a.axisTag=='wght' else a.defaultValue) for a in font['fvar'].axes}
        instance=instantiateVariableFont(font,axes,inplace=True)
        filename_out=original.stem+f'-{weight}.woff2'
        instance.save(assets/filename_out)
        rules.append(re.sub(r'font-weight:[^;]+;',f'font-weight: {weight};',face).replace(filename,filename_out))
(assets/'fonts.css').write_text('/* Static weight instances for consistent rendering across browser font engines. */\n'+'\n'.join(rules)+'\n',encoding='utf-8')
print('Created',len(rules),'static font faces')
