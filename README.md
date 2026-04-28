# Instagram Scraper 🚀

Este proyecto es una herramienta de scraping diseñada para extraer datos de interacción (likes y comentarios) de perfiles públicos de Instagram. El sistema utiliza **Scrapy** como motor principal para gestionar la navegación y el almacenamiento de datos, junto a un **Dashboard visual** para mostrar los resultados.

---

## 1. Análisis de Solicitudes Web
Para obtener la información, primero se analizó cómo Instagram entrega sus datos:

* **Contenido Dinámico:** Instagram usa JavaScript para cargar los números de likes y comentarios. Esto significa que un scraper normal no los vería. Por eso, integré **Playwright** dentro del flujo de Scrapy, lo que permite abrir un navegador real de forma invisible para que los datos carguen antes de que la araña los recolecte.
* **Acceso y Sesiones:** La plataforma limita mucho la información si no detecta una sesión activa. Para solucionar esto, configuré Scrapy para que utilice un archivo `cookies.json`, permitiéndole trabajar como si fuera un usuario real autenticado.

---

## 2. Estrategia para evitar bloqueos
Como Instagram es muy estricto con los bots, apliqué varias configuraciones en los `settings.py` de Scrapy para pasar desapercibida:

* **Uso de User-Agent:** El bot se identifica con un "disfraz" de navegador para no parecer un script de Python.
* **Tiempos de espera:** Añadí pausas aleatorias en el código para simular que un humano está viendo el post, evitando que Instagram detecte ráfagas de peticiones sospechosas.
* **Selectores Robustos:** En lugar de usar las clases de diseño (CSS) de Instagram, que cambian casi cada semana, utilicé **Selectores de Atributos sobre Metatags**. Al extraer los datos directamente de las etiquetas meta, el bot es mucho más estable.

---

## 3. Lógica y Desafíos

### Cómo funciona el proceso con Scrapy:
1.  **Carga de Cookies:** Al iniciar la araña, Scrapy lee el archivo de sesión para entrar con permiso.
2.  **Extracción de URLs:** Scrapy recorre el perfil principal y genera una lista de links de los últimos posts para que el bot los visite uno por uno.
3.  **Captura de Datos con Playwright:** En cada link, Playwright espera a que carguen los metadatos y Scrapy extrae la descripción técnica de la página.
4.  **Procesamiento de Items:** Como la información viene mezclada en un párrafo, usé lógica de Python para separar los likes y comentarios, asegurando que solo se guarden números limpios.
5.  **Visualización:** Los datos se exportan automáticamente a un archivo `resultados.json`, el cual es leído por el Dashboard en `index.html`.

### Desafíos encontrados:
El mayor reto fue coordinar Scrapy con Playwright, ya que son tecnologías que trabajan de forma asíncrona. Lograr que la araña esperara el tiempo justo para que aparecieran los datos sin que el proceso se volviera demasiado lento fue clave para el éxito del proyecto.

---

## 🛠️ Herramientas utilizadas
* **Python (Scrapy + Playwright):** Para la extracción y automatización.
* **JSON:** Para el almacenamiento estructurado de los datos.
* **HTML, CSS (Bootstrap) y JavaScript:** Para la interfaz del Dashboard.

---

## 🚀 Cómo usarlo

1. Tener las cookies actualizadas en el archivo `cookies.json`.
2. **Activa el entorno virtual:**

   .\venv\Scripts\Activate.ps1

3. **Correr la araña desde la terminal:**

    scrapy crawl instagram -a perfil=NOMBRE_USUARIO -o resultados.json

4. **Para ver el Dashboard, inicia un servidor local de Python en la carpeta del proyecto:**

    python -m http.server 8000

5. **Abre tu navegador y entra a: http://localhost:8000**