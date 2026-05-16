import os

template_path = r'c:\Users\Siro\Desktop\repositorios antigravity\branding_template.html'
output_dir = r'c:\Users\Siro\Desktop\repositorios antigravity\carrusel_mitos'

os.makedirs(output_dir, exist_ok=True)

with open(template_path, 'r', encoding='utf-8') as f:
    template = f.read()

start_marker = '<div class="slide-container">'
end_marker = '</body>'
start_idx = template.find(start_marker) + len(start_marker)
end_idx = template.rfind(end_marker) # last occurrence just in case

prefix = template[:start_idx]
suffix = template[end_idx:]

slides = [
    {
        'filename': 'slide_1_portada.html',
        'html': '''
        <div>
            <h1>
                <span class="title-main">3 Mitos que</span><br>
                <span class="title-secondary">te hacen perder plata</span>
            </h1>
        </div>
        <div class="content">
            <div class="image-container">
                <img src="file:///C:/Users/Siro/.gemini/antigravity/brain/dc8ed0a0-ca12-40cb-85a7-0de40b9d00cc/portada_real_1778857863606.png" alt="Portada">
            </div>
            <p>Cuidar tu auto no debería vaciar tu billetera. Descubrí si estás cayendo en estas trampas clásicas.</p>
        </div>
        <div class="footer">
            <span>@bymlubricentro</span>
            <span>Deslizá ➔</span>
        </div>
        '''
    },
    {
        'filename': 'slide_2_motor.html',
        'html': '''
        <div>
            <h1>
                <span class="title-main">Mito #1:</span><br>
                <span class="title-secondary">Calentar el motor</span>
            </h1>
        </div>
        <div class="content">
            <div class="image-container">
                <img src="file:///C:/Users/Siro/.gemini/antigravity/brain/dc8ed0a0-ca12-40cb-85a7-0de40b9d00cc/motor_real_1778857877304.png" alt="Motor">
            </div>
            <p><strong>¿Dejarlo 5 minutos en invierno? FALSO.</strong> En autos modernos, con 30 segundos basta. Lo demás es tirar nafta y dañar los cilindros por exceso de combustible.</p>
        </div>
        <div class="footer">
            <span>@bymlubricentro</span>
            <span>Deslizá ➔</span>
        </div>
        '''
    },
    {
        'filename': 'slide_3_aceite.html',
        'html': '''
        <div>
            <h1>
                <span class="title-main">Mito #2:</span><br>
                <span class="title-secondary">Aceite cada 5.000km</span>
            </h1>
        </div>
        <div class="content">
            <div class="image-container">
                <img src="file:///C:/Users/Siro/.gemini/antigravity/brain/dc8ed0a0-ca12-40cb-85a7-0de40b9d00cc/aceite_real_1778857891694.png" alt="Aceite">
            </div>
            <p><strong>FALSO.</strong> Los lubricantes sintéticos actuales están diseñados para durar mucho más. Cambiarlo antes solo beneficia al que te lo vende. Siempre leé el manual.</p>
        </div>
        <div class="footer">
            <span>@bymlubricentro</span>
            <span>Deslizá ➔</span>
        </div>
        '''
    },
    {
        'filename': 'slide_4_neumaticos.html',
        'html': '''
        <div>
            <h1>
                <span class="title-main">Mito #3:</span><br>
                <span class="title-secondary">Bajar presión en ruta</span>
            </h1>
        </div>
        <div class="content">
            <div class="image-container">
                <img src="file:///C:/Users/Siro/.gemini/antigravity/brain/dc8ed0a0-ca12-40cb-85a7-0de40b9d00cc/neumatico_real_1778857907336.png" alt="Neumáticos">
            </div>
            <p><strong>PELIGROSO.</strong> Usá siempre la presión que indica el fabricante. Una presión baja aumenta drásticamente el consumo y el riesgo de reventones en alta velocidad.</p>
        </div>
        <div class="footer">
            <span>@bymlubricentro</span>
            <span>Deslizá ➔</span>
        </div>
        '''
    },
    {
        'filename': 'slide_5_cta.html',
        'html': '''
        <div style="text-align: center; margin-bottom: 20px;">
            <h1>
                <span class="title-secondary">Dejá de</span><br>
                <span class="title-main">Perder Plata</span>
            </h1>
        </div>
        <div class="content" style="text-align: center; align-items: center; justify-content: flex-start; margin-top: 40px;">
            <p style="font-size: 55px;">Asesorate con los verdaderos expertos.</p>
            <p style="color: var(--accent-color); font-weight: bold; margin-top: 60px; font-size: 45px;">🔥 Neumáticos en 6 Cuotas Sin Interés</p>
            <p style="color: var(--accent-color); font-weight: bold; margin-top: 20px; font-size: 45px;">🔥 Envíos a todo el país</p>
            <a href="https://www.bymlubricentro.com" class="cta-button" style="text-decoration: none;">Comprar Ahora</a>
        </div>
        <div class="footer" style="margin-top: auto;">
            <span>@bymlubricentro</span>
            <span>Guardá este post 📌</span>
        </div>
        '''
    }
]

for slide in slides:
    new_html = prefix + '\n' + slide['html'] + '\n</div>\n' + suffix
    with open(os.path.join(output_dir, slide['filename']), 'w', encoding='utf-8') as f:
        f.write(new_html)

print(f"Generated {len(slides)} slides in {output_dir}")
