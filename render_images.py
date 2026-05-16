from html2image import Html2Image
import os
import glob

hti = Html2Image()
# Asegurar que no haya scrollbars en la foto
hti.browser.flags = ['--default-background-color=15130f', '--hide-scrollbars']

html_dir = r'c:\Users\Siro\Desktop\repositorios antigravity\carrusel_hankook'
files = sorted(glob.glob(os.path.join(html_dir, '*.html')))

print(f"Encontrados {len(files)} archivos HTML para renderizar.")

for f in files:
    out_name = os.path.basename(f).replace('.html', '.png')
    out_path = os.path.join(html_dir, out_name)
    
    url = f'file:///{f.replace("\\", "/")}'
    print(f"Renderizando {out_name}...")
    
    # Tomar captura a 1080x1350
    hti.screenshot(url=url, save_as=out_name, size=(1080, 1350))
    
    # Mover a la carpeta correcta
    if os.path.exists(out_name):
        if os.path.exists(out_path):
            os.remove(out_path)
        os.rename(out_name, out_path)
        print(f"Guardado exitosamente: {out_path}")
    else:
        print(f"Error generando {out_name}")

print("¡Proceso completado!")
