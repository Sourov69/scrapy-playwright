#Reporting issues

import scrapy
from scrapy_playwright.page import PageMethod
class ExampleSpider(scrapy.Spider):
    name = "example"

    def start_requests(self):
        yield scrapy.Request(
            url="https://example.org",
            meta = {
                "playwright" : True,
                "playwright_page_methods" : [
                    PageMethod("screenshot", path="example.png", full_page=True)

                ],
            },
        )


# Translating it into playwright

import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page()
        await page.goto("https://example.org")
        await page.screenshot(path="example.png", full_page=True)
        await browser.close()

asyncio.run(main())