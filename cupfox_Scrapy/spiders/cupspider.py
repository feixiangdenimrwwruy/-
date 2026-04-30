import os
import re
import scrapy
import subprocess
from scrapy import Request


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
# https://www.cupfox.in/vod-detail/202264263.html
class CupspiderSpider(scrapy.Spider):
    name = "cupspider"

    def __init__(self, start_url=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.start_url = start_url

    #allowed_domains = ["www.cupfox.in"]
    allowed_domains = None
    # start_urls = ["https://www.cupfox.in//vod-detail/202630021.html"]
    def start_requests(self):
        if self.start_url:
            yield Request(self.start_url)
        else:
            yield Request(
                "https://www.cupfox.in//vod-detail/202630021.html"
            )

    def parse(self, response):
        plays_info = response.xpath('//div[@id="plays"]//span[contains(@ep_slug, "ep")]/@ep_slug').getall()
        title = response.xpath('//div[contains(@class, "movie-list-header")]/span/text()').get()

        os.makedirs(f'../{title}', exist_ok=True)


        # base_url = 'https://www.cupfox.in/tea/202630021-'
        # https: // www.cupfox. in / tea / 202264263 - ep10
        base_url = 'https://www.cupfox.in/tea/' + self.start_url.rsplit('/', 1)[1].split('.')[0] + '-'
        for play in plays_info:
            if os.path.exists(f"../{title}/{play}.mp4"):
                print(f"{play} 已存在,跳过-----------------------------")
                continue
            href_add = base_url + play
            print(href_add)
            yield Request(
                url=href_add,
                callback=self.parse_m3u8,
                meta={"episode": play, "title": title}
            )
            # break # 测试一个

    def parse_m3u8(self, response):
        episode = response.meta['episode']
        title = response.meta['title']
        res_m3u8 = response.json()
        # 获取index_m3u8
        index_m3u8 = res_m3u8['video_plays'][0]['play_data']
        # print(12 * "#")
        # print(index_m3u8)
        yield Request(
            url=index_m3u8,
            callback=self.parse_real_m3u8,
            meta={
                'episode': episode,
                'index_url': index_m3u8,
                "title": title
            }
        )


    def parse_real_m3u8(self, response):
        print(12 * "*")
        base = response.meta['index_url'].rsplit('/', 1)[0] + '/'
        episode = response.meta['episode']
        title = response.meta['title']

        real_m3u8 = None
        print(12 * "*")
        print(response.text.splitlines())
        for line in response.text.splitlines():
            line = line.strip()
            if line and not line.startswith('#'):
                if "index" in line:
                    real_m3u8 = response.urljoin(line)
                    print("index:" + 12 * "@")
                    print(real_m3u8)
                    break
                real_m3u8 = base + line
                print(12*"@")
                print(real_m3u8)
                break

        if real_m3u8:
            self.logger.info(f"\n✅ 真实m3u8获取成功：{real_m3u8}")
            self.logger.info(f"🚀 开始自动下载并合成视频：{episode}.mp4")

            self.download_with_ffmpeg(real_m3u8, f"../{title}/{episode}.mp4")


    def download_with_ffmpeg(self, m3u8_url, output_name):
        cmd = [
            r"D:\Tool\ffmpeg-master-latest-win64-gpl-shared\ffmpeg-master-latest-win64-gpl-shared\bin\ffmpeg.exe",
            "-i", m3u8_url,
            "-c", "copy",
            "-y",
            output_name
        ]

        subprocess.run(
            cmd,
            # stdout=subprocess.DEVNULL,
            # stderr=subprocess.DEVNULL,
            # check=False
        )

        self.logger.info(f"\n🎉 视频合成完成：{output_name}")


