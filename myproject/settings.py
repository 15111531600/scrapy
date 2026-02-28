# Scrapy settings for myproject project
#
# For simplicity, this file contains only settings considered important or
# commonly used. You can find more settings consulting the documentation:
#
#     https://docs.scrapy.org/en/latest/topics/settings.html
#     https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#     https://docs.scrapy.org/en/latest/topics/spider-middleware.html

BOT_NAME = "myproject"

SPIDER_MODULES = ["myproject.spiders"]
NEWSPIDER_MODULE = "myproject.spiders"

ADDONS = {}


# Crawl responsibly by identifying yourself (and your website) on the user-agent
#USER_AGENT = "myproject (+http://www.yourdomain.com)"

# Obey robots.txt rules
ROBOTSTXT_OBEY = True

# Concurrency and throttling settings
#CONCURRENT_REQUESTS = 16
CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

# MySQL 数据库配置
MYSQL_HOST = 'localhost'          # 数据库主机地址
MYSQL_PORT = 3306                  # 数据库端口
MYSQL_DATABASE = 'scrapy_bd'       # 数据库名称，需提前创建
MYSQL_USER = 'root'       # 数据库用户名
MYSQL_PASSWORD = '123456'   # 数据库密码
MYSQL_CHARSET = 'utf8mb4'          # 字符集，推荐使用 utf8mb4 支持更多字符
MYSQL_TABLE = 'raw_douban_movie_info'          # 字符集，推荐使用 utf8mb4 支持更多字符

ITEM_PIPELINES = {
   'myproject.pipelines.MySQLPipeline': 300,  # 请将 your_project_name 替换为你的实际项目名
   'myproject.pipelines.RedisPipeline': 300,
}

# 1. 使用 scrapy-redis 的去重过滤器（将指纹存在 Redis 的 Set 中）
DUPEFILTER_CLASS = "scrapy_redis.dupefilter.RFPDupeFilter"

# 2. 使用 scrapy-redis 的调度器（将请求队列存在 Redis 的 List 或 ZSet 中）
SCHEDULER = "scrapy_redis.scheduler.Scheduler"

# 3. 设置调度器是否持久化
# 设置为 True，爬虫关闭后，Redis 中的请求队列和去重指纹不会被清空，
# 下次启动时可以继续爬取（实现断点续爬）。
SCHEDULER_PERSIST = True

# 4. 配置 Redis 连接信息（两种方式任选一种）
# 方式A：使用 REDIS_URL（推荐，简洁）
REDIS_URL = 'redis://:[password]@[host]:[port]/[db]'

# Disable cookies (enabled by default)
#COOKIES_ENABLED = False

# Disable Telnet Console (enabled by default)
#TELNETCONSOLE_ENABLED = False

# Override the default request headers:
#DEFAULT_REQUEST_HEADERS = {
#    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
#    "Accept-Language": "en",
#}

# Enable or disable spider middlewares
# See https://docs.scrapy.org/en/latest/topics/spider-middleware.html
#SPIDER_MIDDLEWARES = {
#    "myproject.middlewares.MyprojectSpiderMiddleware": 543,
#}

# Enable or disable downloader middlewares
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#DOWNLOADER_MIDDLEWARES = {
#    "myproject.middlewares.MyprojectDownloaderMiddleware": 543,
#}

# Enable or disable extensions
# See https://docs.scrapy.org/en/latest/topics/extensions.html
#EXTENSIONS = {
#    "scrapy.extensions.telnet.TelnetConsole": None,
#}

# Configure item pipelines
# See https://docs.scrapy.org/en/latest/topics/item-pipeline.html
#ITEM_PIPELINES = {
#    "myproject.pipelines.MyprojectPipeline": 300,
#}

# Enable and configure the AutoThrottle extension (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/autothrottle.html
#AUTOTHROTTLE_ENABLED = True
# The initial download delay
#AUTOTHROTTLE_START_DELAY = 5
# The maximum download delay to be set in case of high latencies
#AUTOTHROTTLE_MAX_DELAY = 60
# The average number of requests Scrapy should be sending in parallel to
# each remote server
#AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
# Enable showing throttling stats for every response received:
#AUTOTHROTTLE_DEBUG = False

# Enable and configure HTTP caching (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html#httpcache-middleware-settings
#HTTPCACHE_ENABLED = True
#HTTPCACHE_EXPIRATION_SECS = 0
#HTTPCACHE_DIR = "httpcache"
#HTTPCACHE_IGNORE_HTTP_CODES = []
#HTTPCACHE_STORAGE = "scrapy.extensions.httpcache.FilesystemCacheStorage"

# Set settings whose default value is deprecated to a future-proof value
FEED_EXPORT_ENCODING = "utf-8"
