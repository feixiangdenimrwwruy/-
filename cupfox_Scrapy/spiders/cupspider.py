import scrapy


class CupspiderSpider(scrapy.Spider):
    name = "cupspider"
    allowed_domains = ["www.cupfox.in"]
    start_urls = ["https://www.cupfox.in//vod-detail/202630021.html"]

    def parse(self, response):
        print(response.url)
        print(response.text)
