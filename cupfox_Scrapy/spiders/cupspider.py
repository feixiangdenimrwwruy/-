import scrapy



'''
{
    "video_plays": [
        {
            "play_data": "https://vip.ffzy-video.com/20260426/42381_1e344f02/index.m3u8",
            "src_site": "ffzy"
        },
        {
            "play_data": "https://v.lzcdn27.com/20260426/9357_9d44f9ca/index.m3u8",
            "src_site": "lzzy"
        },
    ],
    "html_content": "\t\t\t\t\t\t\n\t\t\t\t\t\t\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t<span class=\"jsx-1533629826 movie-list-subject pbtn\" counter0=\"0\">FF\u4e91   </span>\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t<span class=\"jsx-1533629826 movie-list-subject pbtn\" counter0=\"1\">LZ\u4e91   </span>\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t<span class=\"jsx-1533629826 movie-list-subject pbtn\" counter0=\"2\">UK\u4e91   </span>\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t<span class=\"jsx-1533629826 movie-list-subject pbtn\" counter0=\"3\">XL\u4e91   </span>\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t<span class=\"jsx-1533629826 movie-list-subject pbtn\" counter0=\"4\">GS\u4e91   </span>\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t<span class=\"jsx-1533629826 movie-list-subject pbtn\" counter0=\"5\">HN\u4e91   </span>\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t<span class=\"jsx-1533629826 movie-list-subject pbtn\" counter0=\"6\">WL\u4e91   </span>\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t<span class=\"jsx-1533629826 movie-list-subject pbtn\" counter0=\"7\">JY\u4e91   </span>\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t<span class=\"jsx-1533629826 movie-list-subject pbtn\" counter0=\"8\">JS\u4e91   </span>\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t<span class=\"jsx-1533629826 movie-list-subject pbtn\" counter0=\"9\">WJ\u4e91   </span>\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t<span class=\"jsx-1533629826 movie-list-subject pbtn\" counter0=\"10\">SN\u4e91   </span>\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t<span class=\"jsx-1533629826 movie-list-subject pbtn\" counter0=\"11\">MD\u4e91   </span>\n\t\t\t\t\t\t\t\n\t\t\t\t\t\t\n\t\t\t\t\t\t\n\t\t\t\t\t\t"
}
https://www.cupfox.in/tea/202630021-ep2
'''

class CupspiderSpider(scrapy.Spider):
    name = "cupspider"
    allowed_domains = ["www.cupfox.in"]
    start_urls = ["https://www.cupfox.in//vod-detail/202630021.html"]

    def parse(self, response):
        plays_info = response.xpath('//div[@id="plays"]//span[contains(@ep_slug, "ep")]/@ep_slug').getall()
        base_url = 'https://www.cupfox.in/tea/202630021-'
        for play in plays_info:
            href_add = base_url + play
            print(href_add)
            yield {
                "href": href_add,
            }
