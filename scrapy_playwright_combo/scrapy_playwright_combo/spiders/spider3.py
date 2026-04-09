from playwright.async_api import Page
import scrapy

class AwesomeSpiderWithPage(scrapy.Spider):
    name = "page_spider"

    def start_requests(self):
        yield scrapy.Request(
            ulr = "https:://example.org",
            classback=self.parse_first,
            meta={
                "playwright": True,
                "playwright_include_page": True
            },
            errback=self.errback_close_page()
        )
    def parse_first(self, response):
        page: Page = response.meta["playwright_page"]
        return scrapy.Request(
            url="https://example.com",
            callback=self.parse_second,
            meta={
                "playwright": True,
                "playwright_include_page": True,
                "playwright_page": page,     
            },
            errback=self.errback_close_page,
        )
    async def parse_second(self, response):
        page: Page = response.meta["playwright_page"]
        title = await page.title()
        await page.close()
        return {"title": title}
    async def errback_close_page(self, failure):
        page: Page = failure.request.meta["playwright_page"]
        await page.close()

    