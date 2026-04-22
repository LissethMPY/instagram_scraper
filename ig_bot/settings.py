BOT_NAME = "ig_bot"
SPIDER_MODULES = ["ig_bot.spiders"]
NEWSPIDER_MODULE = "ig_bot.spiders"

# 1. Activar Playwright para ver contenido dinámico
DOWNLOAD_HANDLERS = {
    "http": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
    "https": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
}

# 2. Configurar del Reactor (Necesario para Playwright)
TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"

# 3. Identidad del navegador (User Agent)
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"

# 4. No obedecer robots.txt (Instagram lo usa para bloquear scrapers)
ROBOTSTXT_OBEY = False

# 5. Configurar del navegador invisible
PLAYWRIGHT_LAUNCH_OPTIONS = {
    "headless": True,  
}

# 6. Codificación para que se lean bien las tildes y ñ
FEED_EXPORT_ENCODING = "utf-8"