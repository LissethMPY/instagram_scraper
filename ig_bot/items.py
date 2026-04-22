import scrapy

class IgBotItem(scrapy.Item):
    url = scrapy.Field()
    likes = scrapy.Field()
    comentarios = scrapy.Field()
    perfil_analizado = scrapy.Field()