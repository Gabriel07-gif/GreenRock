"""Render the public consultant directory from verified profile records."""
from html import escape
import json

FILTERS = [
    ('todos', 'Todos', 'people'),
    ('agua', 'Água e monitoramento', 'monitoring'),
    ('territorio', 'Geoprocessamento', 'mapping'),
    ('quimica', 'Química industrial', 'chemistry'),
    ('juridico', 'Jurídico ambiental', 'scales'),
    ('rochas', 'Rochas ornamentais', 'stone'),
    ('ambiental', 'Geologia e licenciamento', 'geology'),
]

def render_directory(root, people, icon, phone, tel):
    cards = []
    for person in people:
        name = escape(person['name'])
        photo = person['photo'].replace('.png', '.webp')
        initials = ''.join(part[0] for part in person['name'].split()[:2])
        search = ' '.join([person['name'], person['area'], person['summary'], *person['topics'], *person['keywords']])
        contact = f'/contato/?consultor={person["id"]}&area={person["contactArea"]}'
        topics = ''.join(f'<li>{escape(topic)}</li>' for topic in person['topics'])
        contact_areas = escape(json.dumps(person.get('contactAreas', {})), quote=True)
        cards.append(f'''<article class="person-card filter-card" id="perfil-{person['id']}" data-consultant="{person['id']}" data-group="{' '.join(person['groups'])}" data-contact-areas="{contact_areas}" data-search="{escape(search, quote=True)}" aria-labelledby="nome-{person['id']}">
          <div class="person-header">
            <div class="consultant-portrait"><span aria-hidden="true">{initials}</span><img src="{photo}" alt="Foto de {name}" width="{person['photoWidth']}" height="{person['photoHeight']}" loading="lazy" decoding="async"></div>
            <div><h3 id="nome-{person['id']}">{name}</h3><a class="lattes-link" href="{person['lattes']}" target="_blank" rel="noopener noreferrer" aria-label="Currículo Lattes de {name}, abre em nova aba">{icon('book')} Currículo Lattes</a></div>
          </div>
          <div class="person-area">{icon(person['icon'])}<p>{escape(person['area'])}</p></div>
          <p class="person-bio">{escape(person['summary'])}</p>
          <ul class="person-tags" aria-label="Temas de atuação de {name}">{topics}</ul>
          <div class="person-footer"><div class="person-phone"><span>Contato institucional</span><a href="tel:+{tel}" aria-label="Contato institucional Green Rock para {name}: {phone}">{icon('phone')}{phone}</a></div><a class="button button-primary" data-consultant-contact data-default-area="{person['contactArea']}" href="{escape(contact, quote=True)}" aria-label="Consultar disponibilidade de {name}">Consultar disponibilidade</a></div>
        </article>''')
    filters = ''.join(f'<button type="button" class="filter-chip" data-filter="{key}" aria-pressed="{str(key == "todos").lower()}">{icon(symbol)}{label}</button>' for key, label, symbol in FILTERS)
    template = (root / 'templates/consultants.html').read_text(encoding='utf-8')
    values = {'cards': ''.join(cards), 'filters': filters, 'total': str(len(people)), **{f'{key}_icon': icon(key) for key in ('network', 'search', 'book', 'phone')}}
    for key, value in values.items():
        template = template.replace('{{' + key + '}}', value)
    return template
