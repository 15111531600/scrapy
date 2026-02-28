# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter

from myproject import settings  # 导入 settings 配置
import pymysql
from scrapy.exceptions import DropItem


class MySQLPipeline:
    def __init__(self):
        """初始化方法，读取数据库配置"""
        self.host = settings.MYSQL_HOST
        self.port = settings.MYSQL_PORT
        self.db = settings.MYSQL_DATABASE
        self.user = settings.MYSQL_USER
        self.pwd = settings.MYSQL_PASSWORD
        self.charset = settings.MYSQL_CHARSET
        self.table_name = settings.MYSQL_TABLE  # 可以在settings中定义表名

    def open_spider(self, spider):
        """爬虫启动时连接数据库并创建表"""
        try:
            # 连接数据库
            self.conn = pymysql.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.pwd,
                database=self.db,
                charset=self.charset
            )
            self.cursor = self.conn.cursor()

            # 创建表（如果不存在）
            self.create_table_if_not_exists()

            spider.logger.info("MySQL 连接成功，表已确保存在")
        except Exception as e:
            spider.logger.error(f"MySQL 初始化失败: {e}")
            raise

    def create_table_if_not_exists(self):
        """创建数据表（如果不存在）"""
        # 根据你的item结构设计表结构
        create_table_sql = f"""
        CREATE TABLE IF NOT EXISTS `{self.table_name}` (
            `id` int NOT NULL AUTO_INCREMENT,
            `title_cn` varchar(100) NOT NULL,
            `title_en` varchar(100) DEFAULT NULL,
            `link` varchar(500) DEFAULT NULL,
            `actor` varchar(500) DEFAULT NULL,
            `category` varchar(500) NULL DEFAULT NULL,
            `rating` varchar(500) NULL DEFAULT NULL,
            PRIMARY KEY (`id`),
            UNIQUE KEY `unique_url` (`link`)  -- 可选：添加唯一索引防止重复
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
        """

        try:
            self.cursor.execute(create_table_sql)
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            raise Exception(f"创建表失败: {e}")

    def process_item(self, item, spider):
        """处理每一个item，插入数据"""
        # 插入数据（使用INSERT IGNORE避免重复）
        sql = f"""
        INSERT IGNORE INTO `{self.table_name}` (id, title_cn, title_en, link, actor, category) 
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        values = (
            item.get('id', ''),
            item.get('title_cn', ''),
            item.get('title_en', ''),
            item.get('link', ''),
            item.get('actor', ''),
            item.get('category', ''),
        )

        try:
            self.cursor.execute(sql, values)
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            spider.logger.error(f"数据插入失败: {e}")
            raise DropItem(f"Failed to insert item: {e}")

        return item

    def close_spider(self, spider):
        """爬虫关闭时关闭连接"""
        if hasattr(self, 'cursor') and self.cursor:
            self.cursor.close()
        if hasattr(self, 'conn') and self.conn:
            self.conn.close()
        spider.logger.info("MySQL 连接已关闭")