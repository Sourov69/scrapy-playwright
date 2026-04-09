# Executing actions on pages
import scrapy
from scrapy_playwright.page import PageMethod
from playwright.async_api import Page

class ExecuteActionPage(scrapy.Spider):
    name = "execute_action_on_page"

    def start_requests(self):
        yield scrapy.Request(
            ulr = "https://example.org",
            meta = {
                "playwright" : True,
                "playwright_page_methods": [
                    PageMethod("screenshot", path="example.png", full_page=True)
                ] 
            }
        )

    def parse(self, response, **kwargs):
        screenshot = response.meta["playwright_page_methods"][0]


# Produce Same effect as 

class ExecuteActionPage(scrapy.Spider):
    name = "execute_action_on_page"

    def start_requests(self):
        yield scrapy.Request(
            ulr = "https://example.org",
            meta = {
                "playwright" : True,
                "playwright_include__page": True
            }
        )

    async def parse(self, response, **kwargs):
        page = response.meta["playwright_page"]
        screenshot = await page.screenshot(path="example.png", full_page=True)
        await page.close()


## Passing callable objects
async def scroll_page(page: Page) -> str:
    await page.wait_for_selector(selector="div.quote")
    await page.evaluate(".....")
    await page.wait_for_selector(selector="div.quote:nth-child(11)")
    return page.url


import scrapy
from scrapy import Request
from playwright.async_api import Page
from scrapy_playwright.page import PageMethod   # ✅ REQUIRED

