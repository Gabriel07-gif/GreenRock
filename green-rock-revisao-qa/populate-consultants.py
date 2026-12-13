from pathlib import Path
import json
from PIL import Image
root=Path(__file__).resolve().parent.parent/'green-rock-site'
qa=Path(__file__).resolve().parent
records=[
 dict(id='joyce',area='Qualidade, monitoramento e geoestatística',groups=['agua','territorio'],icon='monitoring',contactArea='agua',summary='Geóloga e mestre em Geologia. Pesquisa hidrogeologia, geoquímica, geoestatística e geotecnologias aplicadas ao ambiente.',topics=['Qualidade da água','Geoestatística','Hidrogeologia'],keywords=['monitoramento','geóloga','poço','hidroambiental']),
 dict(id='tomaz',area='Geoprocessamento',groups=['territorio'],icon='mapping',contactArea='geoprocessamento',summary='Geólogo, geógrafo e mestre em Geologia. Atua em pesquisas de sensoriamento remoto, análises geoambientais, risco e vulnerabilidade ambiental.',topics=['Mapas e SIG','Sensoriamento remoto','Análise geoambiental'],keywords=['geólogo','geógrafo','geotecnologias','cartografia']),
 dict(id='fatima',area='Química industrial e assessoria jurídica ambiental',groups=['quimica','juridico'],icon='chemistry',contactArea='quimica',summary='Graduada em Química Industrial e Direito, com mestrado em Engenharia Civil na área de Saneamento Ambiental. Experiência em análises químicas e caracterização de materiais.',topics=['Química industrial','Assessoria jurídica ambiental','Caracterização de materiais'],keywords=['química','direito','ESG','análises físico-químicas']),
 dict(id='luana',area='Assessoria jurídica ambiental',groups=['juridico'],icon='scales',contactArea='juridico',summary='Contato para demandas de assessoria jurídica ambiental, com avaliação de escopo e disponibilidade pela Green Rock.',topics=['Assessoria jurídica','Demandas ambientais'],keywords=['direito','jurídico','legal']),
 dict(id='erika',area='Monitoramento e qualidade de águas',groups=['agua'],icon='water',contactArea='agua',summary='Química industrial, mestre e doutora em Engenharia Civil, na área de Saneamento Ambiental. Experiência em análises químicas, tratamento e monitoramento de águas e efluentes.',topics=['Qualidade de águas','Monitoramento','Efluentes'],keywords=['química','recursos hídricos','saneamento','água']),
 dict(id='joel',area='Rochas ornamentais',groups=['rochas'],icon='stone',contactArea='rochas',summary='Geólogo, mestre e doutor em Geologia. Atua com mineralogia, caracterização de argilas, petrografia de minerais e minérios e técnicas de análise de materiais.',topics=['Mineralogia','Petrografia','Caracterização tecnológica'],keywords=['geólogo','petrógrafo','rochas','mineração']),
 dict(id='luzia',area='Rochas ornamentais',groups=['rochas'],icon='stone',contactArea='rochas',summary='Geóloga, mestre e doutora em Geologia. Experiência em geologia ambiental e caracterização tecnológica de rochas ornamentais.',topics=['Rochas ornamentais','Caracterização tecnológica','Geologia ambiental'],keywords=['geóloga','rochas de revestimento','mineração']),
 dict(id='heury',area='Geologia regional e licenciamento ambiental',groups=['ambiental'],icon='geology',contactArea='ambiental',summary='Geólogo e mestre em Geologia. Atua em geologia regional, licenciamento ambiental e estudos geoambientais que integram topografia e sensoriamento remoto.',topics=['Geologia regional','Licenciamento ambiental','Estudos geoambientais'],keywords=['geólogo','licenças','uso e ocupação','meio ambiente']),
]
for p in records:
    source=json.loads(json.loads((qa/f'cv-{p["id"]}.json').read_text(encoding='utf-8'))['cvdoc'])
    p['name']=source['DADOS-GERAIS']['NOME-COMPLETO']
    if p['id']=='luana':p['name']='Luana Maria dos Santos Mendes'
    p['lattesId']=source['NUMERO-IDENTIFICADOR']
    p['lattes']='https://busca-cv-lattes.cnpq.br/curriculo/'+p['lattesId']
    p['photo']='/assets/consultores/'+p['id']+'.png'
    im=Image.open(root/'dist'/p['photo'].lstrip('/'))
    p['photoWidth'],p['photoHeight']=im.size
    p['photoSource']='https://busca-cv-lattes-api.cnpq.br/busca-textual-api/v1/foto-perfil/'+p['lattesId']
    p['sourceCheckedAt']='2026-12-13'
data=json.loads((root/'content.json').read_text(encoding='utf-8'))
data['consultants']=records
(root/'content.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
build=root/'build.py'
s=build.read_text(encoding='utf-8')
start=s.index('def consultants():')
end=s.index('\ndef contact_form(',start)
s=s[:start]+"def consultants():\n return render_directory(ROOT, DATA['consultants'], icon, PHONE, TEL)\n"+s[end:]
s=s.replace("from urllib.parse import quote", "from urllib.parse import quote\nfrom consultant_directory import render_directory")
s=s.replace(" if not path:\n", " if path == 'consultores':\n  extra += '<link rel=\"stylesheet\" href=\"/assets/consultants.css\">'\n if not path:\n",1)
s=s.replace('Os perfis individuais serão disponibilizados após validação.', 'Os perfis e os currículos estão na página de consultores. Você pode indicar um profissional ao preparar sua mensagem; a equipe verifica escopo e disponibilidade.')
s=s.replace('Atendimento institucional por especialidade.', 'Perfis, áreas de atuação e currículos Lattes. Contato institucional pela Green Rock.')
s=s.replace('Fotografias e composição 3D ilustrativas. Não representam projetos, equipes ou instalações da Green Rock.', 'As paisagens e a cena 3D são ilustrativas. Os retratos da página de consultores identificam os profissionais apresentados.')
s=s.replace("Atualizado em 12 de dezembro de 2026.","Atualizado em 13 de dezembro de 2026.")
build.write_text(s,encoding='utf-8')
print('8 perfis adicionados com nomes, fotos e URLs individuais do Lattes.')
