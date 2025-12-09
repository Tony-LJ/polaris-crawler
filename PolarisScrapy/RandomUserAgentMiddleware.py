# -*- coding: utf-8 -*-
# 在middlewares.py中添加随机User-Agent中间件
import random
from scrapy import signals

class RandomUserAgentMiddleware:
    def __init__(self, user_agents):
        self.user_agents = user_agents

    @classmethod
    def from_crawler(cls, crawler):
        return cls(
            user_agents=crawler.settings.get('USER_AGENTS', [])
        )

    def process_request(self, request, spider):
        request.headers['User-Agent'] = random.choice(self.user_agents)

# 在settings.py中配置用户代理列表
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15',
    # 添加更多用户代理...
]