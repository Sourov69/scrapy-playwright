# Passing callable object : PageMethod do actions

import scrapy
from scrapy import Request
from playwright.async_api import Page
from scrapy_playwright.page import PageMethod   # ✅ REQUIRED

async def scroll_page(page: Page) -> str:
    await page.wait_for_selector("div.quote")
    await page.evaluate("window.scrollBy(0, document.body.scrollHeight)")
    await page.wait_for_selector("div.quote:nth-child(11)")
    return page.url


class MySpider(scrapy.Spider):
    name = "scroll"

    def start_requests(self):
        yield Request(
            url="https://quotes.toscrape.com/scroll",
            meta={
                "playwright": True,
                "playwright_page_methods": [
                    PageMethod(scroll_page)   # 👈 comes from scrapy_playwright
                ],
            },
        )