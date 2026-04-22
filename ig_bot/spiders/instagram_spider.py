import scrapy
import json
from scrapy_playwright.page import PageMethod

class InstagramSpider(scrapy.Spider):
    name = "instagram"

    def __init__(self, perfil=None, *args, **kwargs):
        super(InstagramSpider, self).__init__(*args, **kwargs)
        # El perfil se pasa por terminal con -a perfil=nombre_usuario
        self.perfil = perfil

    def start_requests(self):
        # Carga de credenciales de sesión
        try:
            with open("cookies.json", "r") as f:
                cookies_list = json.load(f)
        except Exception as e:
            self.logger.error(f"Error crítico cargando cookies.json: {e}")
            return

        if not self.perfil:
            self.logger.error("No se proporcionó un perfil. Usa: -a perfil=usuario")
            return

        url = f"https://www.instagram.com/{self.perfil}/"
        
        yield scrapy.Request(
            url,
            cookies=cookies_list,
            meta={
                "playwright": True,
                "playwright_page_methods": [
                    # Esperar a que carguen las publicaciones
                    PageMethod("wait_for_selector", "article", timeout=15000),
                ],
            },
            callback=self.parse_perfil
        )

    def parse_perfil(self, response):
        # Extraer los enlaces de los últimos 10 posts
        posts = response.css('article a::attr(href)').getall()[:10]
        
        for post_url in posts:
            full_url = response.urljoin(post_url)
            yield scrapy.Request(
                full_url,
                callback=self.parse_post,
                meta={
                    "playwright": True,
                    "playwright_page_methods": [
                        # Pausa de seguridad para que Instagram renderice los números
                        PageMethod("wait_for_timeout", 3000),
                    ],
                }
            )

    def parse_post(self, response):
        import re 
        
        # 1. Extraer el texto crudo del meta tag
        meta_desc = response.xpath('//meta[@property="og:description"]/@content').get() or ""
        
        # 2. Buscar los números usando una lógica más flexible (no importa si es minúscula o mayúscula)
        # Buscamos: (números y letras como K/M) seguido de un espacio y la palabra "like" o "comment"
        likes_match = re.search(r'([\d,.]+[KM]?)\s+likes', meta_desc, re.IGNORECASE)
        comments_match = re.search(r'([\d,.]+[KM]?)\s+comments', meta_desc, re.IGNORECASE)

        # 3. Extraer el valor si existe, si no, ponemos "0"
        likes = likes_match.group(1) if likes_match else "0"
        comments = comments_match.group(1) if comments_match else "0"

        yield {
            "url": response.url,
            "likes": likes,
            "comentarios": comments,
            "descripcion_completa": meta_desc,
            "perfil_analizado": self.perfil
        }