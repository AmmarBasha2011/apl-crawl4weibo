"""مولّد تلقائياً — مكتبة crawl4weibo لـ APL.

مكتبة crawl4weibo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crawl4weibo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRAWL4WEIBO_FUNCS = {
    "كراول_4_ويبو_كلي_بارس_ارجس": "crawl4weibo.cli.parse_args",
    "كراول_4_ويبو_كلي_مين": "crawl4weibo.cli.main",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت": "crawl4weibo.core.client.WeiboClient",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_أضف_بروكسي": "crawl4weibo.core.client.WeiboClient.add_proxy",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_امسح_بروكسي_بول": "crawl4weibo.core.client.WeiboClient.clear_proxy_pool",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_جلب_بروكسي_بول_حجم": "crawl4weibo.core.client.WeiboClient.get_proxy_pool_size",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_جلب_بوست_حسب_بيد": "crawl4weibo.core.client.WeiboClient.get_post_by_bid",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_جلب_كل_كومينتس": "crawl4weibo.core.client.WeiboClient.get_all_comments",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_جلب_كومينتس": "crawl4weibo.core.client.WeiboClient.get_comments",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_جلب_وسير_بوستس": "crawl4weibo.core.client.WeiboClient.get_user_posts",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_جلب_وسير_حسب_ويد": "crawl4weibo.core.client.WeiboClient.get_user_by_uid",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_دونلود_بوست_يماجيس": "crawl4weibo.core.client.WeiboClient.download_post_images",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_دونلود_بوستس_يماجيس": "crawl4weibo.core.client.WeiboClient.download_posts_images",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_دونلود_وسير_بوستس_يماجيس": "crawl4weibo.core.client.WeiboClient.download_user_posts_images",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_ريفريش_كوكيس": "crawl4weibo.core.client.WeiboClient.refresh_cookies",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_سيرتش_بوستس": "crawl4weibo.core.client.WeiboClient.search_posts",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_سيرتش_بوستس_حسب_عدد": "crawl4weibo.core.client.WeiboClient.search_posts_by_count",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_سيرتش_كل_بوستس": "crawl4weibo.core.client.WeiboClient.search_all_posts",
    "كراول_4_ويبو_كور_كلينت_ويبو_كلينت_سيرتش_وسيرس": "crawl4weibo.core.client.WeiboClient.search_users",
    "كراول_4_ويبو_مكب_سيرفير_إنشاء_مكب_سيرفير": "crawl4weibo.mcp.server.create_mcp_server",
    "كراول_4_ويبو_مكب_سيرفير_بارس_ارجس": "crawl4weibo.mcp.server.parse_args",
    "كراول_4_ويبو_مكب_سيرفير_مين": "crawl4weibo.mcp.server.main",
    "كراول_4_ويبو_موديلس_بوست_بوست": "crawl4weibo.models.post.Post",
    "كراول_4_ويبو_موديلس_بوست_بوست_إلى_قاموس": "crawl4weibo.models.post.Post.to_dict",
    "كراول_4_ويبو_موديلس_بوست_بوست_فروم_قاموس": "crawl4weibo.models.post.Post.from_dict",
    "كراول_4_ويبو_موديلس_كومينت_كومينت": "crawl4weibo.models.comment.Comment",
    "كراول_4_ويبو_موديلس_كومينت_كومينت_إلى_قاموس": "crawl4weibo.models.comment.Comment.to_dict",
    "كراول_4_ويبو_موديلس_كومينت_كومينت_فروم_قاموس": "crawl4weibo.models.comment.Comment.from_dict",
    "كراول_4_ويبو_موديلس_وسير_وسير": "crawl4weibo.models.user.User",
    "كراول_4_ويبو_موديلس_وسير_وسير_إلى_قاموس": "crawl4weibo.models.user.User.to_dict",
    "كراول_4_ويبو_موديلس_وسير_وسير_فروم_قاموس": "crawl4weibo.models.user.User.from_dict",
    "كراول_4_ويبو_وتيلس_اجينت_اوتبوت_إلى_اوتبوت": "crawl4weibo.utils.agent_output.to_output",
    "كراول_4_ويبو_وتيلس_اجينت_اوتبوت_ساف_استدعاء": "crawl4weibo.utils.agent_output.safe_call",
    "كراول_4_ويبو_وتيلس_اجينت_اوتبوت_سيرياليز_قيمة": "crawl4weibo.utils.agent_output.serialize_value",
    "كراول_4_ويبو_وتيلس_اجينت_اوتبوت_فورمات_نتيجة": "crawl4weibo.utils.agent_output.format_result",
    "كراول_4_ويبو_وتيلس_اجينت_اوتبوت_نورماليز_ديتيل_ليفيل": "crawl4weibo.utils.agent_output.normalize_detail_level",
    "كراول_4_ويبو_وتيلس_اجينت_اوتبوت_هل_خطأ_بيلود": "crawl4weibo.utils.agent_output.is_error_payload",
    "كراول_4_ويبو_وتيلس_بارسير_ويبو_بارسير": "crawl4weibo.utils.parser.WeiboParser",
    "كراول_4_ويبو_وتيلس_بارسير_ويبو_بارسير_بارس_بروفيل_ديتيل": "crawl4weibo.utils.parser.WeiboParser.parse_profile_detail",
    "كراول_4_ويبو_وتيلس_بارسير_ويبو_بارسير_بارس_بوستس": "crawl4weibo.utils.parser.WeiboParser.parse_posts",
    "كراول_4_ويبو_وتيلس_بارسير_ويبو_بارسير_بارس_كومينتس": "crawl4weibo.utils.parser.WeiboParser.parse_comments",
    "كراول_4_ويبو_وتيلس_بارسير_ويبو_بارسير_بارس_وسير_معلومات": "crawl4weibo.utils.parser.WeiboParser.parse_user_info",
    "كراول_4_ويبو_وتيلس_بروكسي_بارسيرس_افتراضي_بروكسي_بارسير": "crawl4weibo.utils.proxy_parsers.default_proxy_parser",
    "كراول_4_ويبو_وتيلس_بروكسي_بارسيرس_بارس_بلين_نص_بروكسيس": "crawl4weibo.utils.proxy_parsers.parse_plain_text_proxies",
    "كراول_4_ويبو_وتيلس_بروكسي_بارسيرس_بارس_جسون_بروكسيس": "crawl4weibo.utils.proxy_parsers.parse_json_proxies",
    "كراول_4_ويبو_وتيلس_بروكسي_بروكسي_بول": "crawl4weibo.utils.proxy.ProxyPool",
    "كراول_4_ويبو_وتيلس_بروكسي_بروكسي_بول_أضف_بروكسي": "crawl4weibo.utils.proxy.ProxyPool.add_proxy",
    "كراول_4_ويبو_وتيلس_بروكسي_بروكسي_بول_إعداد": "crawl4weibo.utils.proxy.ProxyPoolConfig",
    "كراول_4_ويبو_وتيلس_بروكسي_بروكسي_بول_احذف_بروكسي": "crawl4weibo.utils.proxy.ProxyPool.remove_proxy",
    "كراول_4_ويبو_وتيلس_بروكسي_بروكسي_بول_امسح_بول": "crawl4weibo.utils.proxy.ProxyPool.clear_pool",
    "كراول_4_ويبو_وتيلس_بروكسي_بروكسي_بول_جلب_بروكسي": "crawl4weibo.utils.proxy.ProxyPool.get_proxy",
    "كراول_4_ويبو_وتيلس_بروكسي_بروكسي_بول_جلب_بول_حجم": "crawl4weibo.utils.proxy.ProxyPool.get_pool_size",
    "كراول_4_ويبو_وتيلس_بروكسي_بروكسي_بول_جلب_بول_كاباسيتي": "crawl4weibo.utils.proxy.ProxyPool.get_pool_capacity",
    "كراول_4_ويبو_وتيلس_بروكسي_بروكسي_بول_جلب_ونك_بوفير_حجم": "crawl4weibo.utils.proxy.ProxyPool.get_once_buffer_size",
    "كراول_4_ويبو_وتيلس_بروكسي_بروكسي_بول_هل_ينابليد": "crawl4weibo.utils.proxy.ProxyPool.is_enabled",
    "كراول_4_ويبو_وتيلس_دونلودير_يماج_دونلودير": "crawl4weibo.utils.downloader.ImageDownloader",
    "كراول_4_ويبو_وتيلس_دونلودير_يماج_دونلودير_جلب_دونلود_إحصاءات": "crawl4weibo.utils.downloader.ImageDownloader.get_download_stats",
    "كراول_4_ويبو_وتيلس_دونلودير_يماج_دونلودير_دونلود_بوست_يماجيس": "crawl4weibo.utils.downloader.ImageDownloader.download_post_images",
    "كراول_4_ويبو_وتيلس_دونلودير_يماج_دونلودير_دونلود_بوستس_يماجيس": "crawl4weibo.utils.downloader.ImageDownloader.download_posts_images",
    "كراول_4_ويبو_وتيلس_دونلودير_يماج_دونلودير_دونلود_يماج": "crawl4weibo.utils.downloader.ImageDownloader.download_image",
    "كراول_4_ويبو_وتيلس_كوكي_فيتشير_فيتش_كوكيس_بروسير": "crawl4weibo.utils.cookie_fetcher.fetch_cookies_browser",
    "كراول_4_ويبو_وتيلس_كوكي_فيتشير_فيتش_كوكيس_سيمبل": "crawl4weibo.utils.cookie_fetcher.fetch_cookies_simple",
    "كراول_4_ويبو_وتيلس_كوكي_فيتشير_كوكي_فيتشير": "crawl4weibo.utils.cookie_fetcher.CookieFetcher",
    "كراول_4_ويبو_وتيلس_كوكي_فيتشير_كوكي_فيتشير_فيتش_كوكيس": "crawl4weibo.utils.cookie_fetcher.CookieFetcher.fetch_cookies",
    "كراول_4_ويبو_وتيلس_لوجير_جلب_لوجير": "crawl4weibo.utils.logger.get_logger",
    "كراول_4_ويبو_وتيلس_لوجير_سيتوب_لوجير": "crawl4weibo.utils.logger.setup_logger",
    "كراول_4_ويبو_وتيلس_معدل_حد_معدل_حد": "crawl4weibo.utils.rate_limit.rate_limit",
    "كراول_4_ويبو_وتيلس_معدل_حد_معدل_حد_إعداد": "crawl4weibo.utils.rate_limit.RateLimitConfig",
    "كراول_4_ويبو_وتيلس_معدل_حد_معدل_حد_إعداد_جلب_تأخير": "crawl4weibo.utils.rate_limit.RateLimitConfig.get_delay",
    "كراول_4_ويبو_وتيلس_نورماليزيرس_بارس_لابيل_ديسك": "crawl4weibo.utils.normalizers.parse_label_desc",
    "كراول_4_ويبو_وتيلس_وسير_فيلتيرس_بارس_بيرثدي_أجزاء": "crawl4weibo.utils.user_filters.parse_birthday_parts",
    "كراول_4_ويبو_وتيلس_وسير_فيلتيرس_صفّي_وسيرس": "crawl4weibo.utils.user_filters.filter_users",
    "كراول_4_ويبو_وتيلس_وسير_فيلتيرس_طابق_بيرثدي": "crawl4weibo.utils.user_filters.match_birthday",
    "كراول_4_ويبو_وتيلس_وسير_فيلتيرس_طابق_جيندير": "crawl4weibo.utils.user_filters.match_gender",
    "كراول_4_ويبو_وتيلس_وسير_فيلتيرس_طابق_نص": "crawl4weibo.utils.user_filters.match_text",
    "كراول_4_ويبو_وتيلس_وسير_فيلتيرس_كالكولات_اج": "crawl4weibo.utils.user_filters.calculate_age",
    "كراول_4_ويبو_وتيلس_وسير_فيلتيرس_نورماليز_اج_مدى": "crawl4weibo.utils.user_filters.normalize_age_range",
    "كراول_4_ويبو_وتيلس_وسير_فيلتيرس_نورماليز_جيندير": "crawl4weibo.utils.user_filters.normalize_gender",
    "كراول_4_ويبو_وتيلس_وسير_فيلتيرس_نورماليز_نص": "crawl4weibo.utils.user_filters.normalize_text",
    "كراول_4_ويبو_يكسيبتيونس_أساس_اوثينتيكاتيون_خطأ": "crawl4weibo.exceptions.base.AuthenticationError",
    "كراول_4_ويبو_يكسيبتيونس_أساس_بارس_خطأ": "crawl4weibo.exceptions.base.ParseError",
    "كراول_4_ويبو_يكسيبتيونس_أساس_كراول_خطأ": "crawl4weibo.exceptions.base.CrawlError",
    "كراول_4_ويبو_يكسيبتيونس_أساس_معدل_حد_خطأ": "crawl4weibo.exceptions.base.RateLimitError",
    "كراول_4_ويبو_يكسيبتيونس_أساس_نيتورك_خطأ": "crawl4weibo.exceptions.base.NetworkError",
    "كراول_4_ويبو_يكسيبتيونس_أساس_وسير_نوت_فاوند_خطأ": "crawl4weibo.exceptions.base.UserNotFoundError",
    "كراول_4_ويبو_يكسيبتيونس_أساس_ينفاليد_إعداد_خطأ": "crawl4weibo.exceptions.base.InvalidConfigError",
}

CRAWL4WEIBO_CONSTS = {
    "كراول_4_ويبو_كلي_ديتيل_LEVEL_كومباكت": "crawl4weibo.cli.DETAIL_LEVEL_COMPACT",
    "كراول_4_ويبو_مكب_سيرفير_ديتيل_LEVEL_FULL": "crawl4weibo.mcp.server.DETAIL_LEVEL_FULL",
    "كراول_4_ويبو_مكب_سيرفير_ديتيل_LEVEL_كومباكت": "crawl4weibo.mcp.server.DETAIL_LEVEL_COMPACT",
    "كراول_4_ويبو_موديلس_بوست_TYPE_تشيكينج": "crawl4weibo.models.post.TYPE_CHECKING",
    "كراول_4_ويبو_وتيلس_اجينت_اوتبوت_POST_TEXT_بريفيو_LIMIT": "crawl4weibo.utils.agent_output.POST_TEXT_PREVIEW_LIMIT",
    "كراول_4_ويبو_وتيلس_اجينت_اوتبوت_USER_DESC_بريفيو_LIMIT": "crawl4weibo.utils.agent_output.USER_DESC_PREVIEW_LIMIT",
    "كراول_4_ويبو_وتيلس_اجينت_اوتبوت_ديتيل_LEVEL_FULL": "crawl4weibo.utils.agent_output.DETAIL_LEVEL_FULL",
    "كراول_4_ويبو_وتيلس_اجينت_اوتبوت_ديتيل_LEVEL_كومباكت": "crawl4weibo.utils.agent_output.DETAIL_LEVEL_COMPACT",
    "كراول_4_ويبو_وتيلس_اجينت_اوتبوت_كومينت_TEXT_بريفيو_LIMIT": "crawl4weibo.utils.agent_output.COMMENT_TEXT_PREVIEW_LIMIT",
    "كراول_4_ويبو_وتيلس_كوكي_فيتشير_LOGIN_URL": "crawl4weibo.utils.cookie_fetcher.LOGIN_URL",
    "كراول_4_ويبو_وتيلس_كوكي_فيتشير_موبيل_URL": "crawl4weibo.utils.cookie_fetcher.MOBILE_URL",
}

IMPORT_MODULES = ['crawl4weibo', 'crawl4weibo.cli', 'crawl4weibo.core.client', 'crawl4weibo.exceptions.base', 'crawl4weibo.mcp.server', 'crawl4weibo.models.comment', 'crawl4weibo.models.post', 'crawl4weibo.models.user', 'crawl4weibo.utils.agent_output', 'crawl4weibo.utils.cookie_fetcher', 'crawl4weibo.utils.downloader', 'crawl4weibo.utils.logger', 'crawl4weibo.utils.normalizers', 'crawl4weibo.utils.parser', 'crawl4weibo.utils.proxy', 'crawl4weibo.utils.proxy_parsers', 'crawl4weibo.utils.rate_limit', 'crawl4weibo.utils.user_filters']
IMPORT_CHECK = r"(?<![\w.])(?:crawl4weibo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRAWL4WEIBO_HELP = [
    "# crawl4weibo - مكتبة crawl4weibo للغة APL",
]

_CRAWL4WEIBO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _crawl4weibo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRAWL4WEIBO_CONSTS:
        return CRAWL4WEIBO_CONSTS[word]
    if word in CRAWL4WEIBO_FUNCS:
        return CRAWL4WEIBO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRAWL4WEIBO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRAWL4WEIBO_TOKEN.sub(_crawl4weibo_replace, text)
