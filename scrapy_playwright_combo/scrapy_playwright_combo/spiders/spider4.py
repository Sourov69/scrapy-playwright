from playwright.async_api import Page
import scrapy

class AwesomeSpiderWithPage(scrapy.Spider):
    name = "page_spider"

    def start_requests(self):
        yield scrapy.Request(
            ulr = "https://example.org",
            meta={
                "playwright": True,
                "playwright_context": "new",
                "playwright_context_kwargs": {
                    "java_script_enabled": False,
                    "ignore_https_errors": True,
                    "proxy": {
                        "server": "http://myproxy.com:3128",
                        "username": "user",
                        "password": "pass"
                    }
                }
            }
        )
    def parse(self, response, **kwargs):
        yield scrapy.Request(
            ulr = "https://example.org",
            callback=self.parse_in_new_context,
            errback = self.close_context_on_errback,
            meta = {
                "playwright": True,
                "playwright_context": "awesome_context",
                "playwright_include_page": True
            }
        )

    async def parse_in_new_context(self, response):
        page = response.meta["playwright_page"]
        title = await page.title()
        await page.close()
        await page.context.close()
        return {"title": title}
    async def close_context_on_error(self, failure):
        page = failure.request.meta(["playwright_page"])
        await page.close()
        await page.context.close()