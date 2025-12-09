# -*- coding: utf-8 -*-
import datetime

import scrapy
import json
from urllib.parse import urljoin

from scrapy_redis.spiders import RedisSpider
from PolarisScrapy.items import ComicItem


class DistributedKuaikanSpider(RedisSpider):
    """
    分布式爬虫
    """
    name = 'distributed_kuaikan'
    redis_key = 'kuaikan:start_urls'

    def __init__(self, *args, **kwargs):
        super(DistributedKuaikanSpider, self).__init__(*args, **kwargs)
        self.allowed_domains = ['www.kuaikanmanhua.com']

    def parse(self, response):
        # 解析漫画列表页
        comics = response.css('.TopicList .topic-item')
        for comic in comics:
            detail_url = comic.css('a::attr(href)').get()
            if detail_url:
                yield scrapy.Request(
                    url=urljoin(response.url, detail_url),
                    callback=self.parse_comic_detail
                )

        # 分页处理
        next_page = response.css('.next-page::attr(href)').get()
        if next_page:
            yield scrapy.Request(
                url=urljoin(response.url, next_page),
                callback=self.parse
            )

    def parse_comic_detail(self, response):
        # 解析漫画详情页
        item = ComicItem()

        # 提取基本信息
        item['title'] = response.css('.comic-title::text').get()
        item['author'] = response.css('.author-name::text').get()
        item['description'] = response.css('.comic-description::text').get()
        item['cover_url'] = response.css('.cover img::attr(src)').get()
        item['tags'] = response.css('.tags .tag::text').getall()
        item['likes'] = response.css('.like-count::text').get()
        item['comments'] = response.css('.comment-count::text').get()
        item['source_url'] = response.url
        item['crawl_time'] = datetime.now().isoformat()

        # 提取章节信息
        chapters = []
        for chapter in response.css('.chapter-list li'):
            chapter_info = {
                'title': chapter.css('.chapter-title::text').get(),
                'url': urljoin(response.url, chapter.css('a::attr(href)').get()),
                'update_time': chapter.css('.update-time::text').get()
            }
            chapters.append(chapter_info)

        item['chapters'] = chapters

        yield item