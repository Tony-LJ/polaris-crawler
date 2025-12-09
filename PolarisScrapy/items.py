# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html
import scrapy


# 书籍的详细信息
class BookItem(scrapy.Item):
    book_name = scrapy.Field()  # 书名
    book_img = scrapy.Field()  # 封面
    author = scrapy.Field()  # 作者
    publisher = scrapy.Field()  # 出版社
    ISBN = scrapy.Field()  # ISBN
    book_rate = scrapy.Field()  # 评分
    book_rate_number = scrapy.Field()  # 评分人数
    book_summary = scrapy.Field()  # 简介
    author_intro = scrapy.Field()  # 作者简介
    detail_tags = scrapy.Field()  # 更精细的标签


# 大小标签的对应信息,标签与ISBN的对应关系
class TagItem(scrapy.Item):
    book_big_tag = scrapy.Field()  # 大标签
    book_small_tag = scrapy.Field()  # 小标签
    ISBN = scrapy.Field()  # ISBN

class ComicItem(scrapy.Item):
    title = scrapy.Field()          # 漫画标题
    author = scrapy.Field()         # 作者
    description = scrapy.Field()    # 描述
    cover_url = scrapy.Field()      # 封面URL
    tags = scrapy.Field()           # 标签
    likes = scrapy.Field()          # 喜欢数
    comments = scrapy.Field()       # 评论数
    chapters = scrapy.Field()       # 章节列表
    source_url = scrapy.Field()     # 源URL
    crawl_time = scrapy.Field()     # 爬取时间
    
class PolarisscrapyItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
    pass
