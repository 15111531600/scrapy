from typing import Iterable, Any

import scrapy
# 从 scrapy_redis 导入 RedisSpider
from scrapy_redis.spiders import RedisSpider

class ArticleItem(scrapy.Item):
    """定义你要抓取的数据字段"""
    title_cn = scrapy.Field()  # 文章标题
    title_en = scrapy.Field()  # 文章链接
    link = scrapy.Field()  # 文章内容
    actor = scrapy.Field()  # 发布时间
    category = scrapy.Field()  # 作者
    rating = scrapy.Field()  # 作者


class DouBan(RedisSpider):
    name = "douban"
    # 爬虫会从该键对应的 List 中读取起始 URL
    redis_key = 'myspider:start_urls'
    custom_settings = {
        'DOWNLOAD_DELAY': 3,  # 覆盖全局的下载延迟
        'CONCURRENT_REQUESTS': 8,  # 并发请求数
        'MYSQL_TABLE': 'raw_douban_movie_info',  # 自定义数据库表名
    }

    def start_requests(self) -> Iterable[Any]:
        headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'zh-CN,zh;q=0.9',
            'priority': 'u=0, i',
            'referer': 'https://movie.douban.com/top250',
            'sec-ch-ua': '"Not:A-Brand";v="99", "Google Chrome";v="145", "Chromium";v="145"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-origin',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36',
            # 'cookie': 'bid=P2Q7XIqE87g; _pk_id.100001.4cf6=5ce9b9255ebd2a08.1772265421.; _pk_ses.100001.4cf6=1; ap_v=0,6.0; __utma=30149280.2088741820.1772265422.1772265422.1772265422.1; __utmb=30149280.0.10.1772265422; __utmc=30149280; __utmz=30149280.1772265422.1.1.utmcsr=(direct)|utmccn=(direct)|utmcmd=(none); __utma=223695111.1258547366.1772265422.1772265422.1772265422.1; __utmb=223695111.0.10.1772265422; __utmc=223695111; __utmz=223695111.1772265422.1.1.utmcsr=(direct)|utmccn=(direct)|utmcmd=(none); __yadk_uid=FpR5Ditc6H3lJM7VA4v1oqgSKu5KdAuO',
        }
        url = 'https://movie.douban.com/top250?start=0&filter='
        yield scrapy.Request(url=url, callback=self.douban_parse,headers=headers)

    def douban_parse(self, response):  # print(response.text)
        movie_list = response.xpath('//ol[@class="grid_view"]/li')
        for movie in movie_list:
            title_cn = str(movie.xpath('.//span[@class="title"][1]/text()[0]').extract()).replace("'",'').replace("\\xa0",'')
            try:
                title_en = str(movie.xpath('.//span[@class="title"][2]/text()[0]').extract()).replace("'",'').replace("\\xa0",'')
            except:
                title_en = ''
            link = str(movie.xpath('.//div[@class="hd"]/a/@href').extract()[0]).replace("'",'').replace("\\xa0",'')
            actor = str(movie.xpath('.//div[@class="bd"]/p[1]/text').extract()).replace("'",'').replace("\\xa0",'')
            category = str(movie.xpath('.//div[@class="bd"]/p[2]/text').extract()).replace("'",'').replace("\\xa0",'')
            rating = str(movie.xpath('.//span[@class="rating_num"]/text').extract()).replace("'",'').replace("\\xa0",'')
            yield ArticleItem(title_cn=title_cn, title_en=title_en, link=link, actor=actor, category=category,
                               rating=rating)
