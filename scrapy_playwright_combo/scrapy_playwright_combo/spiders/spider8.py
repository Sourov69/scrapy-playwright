# # Handling Page events
# from playwright.async_api import Dialog
# import scrapy

# async def handle_dialog(dialog: Dialog) -> None:
#     logging.info(f"Handled dialog with message: {dialog.message}")
#     await dialog.dismiss()

# class EventSpider(scrapy.Spider):
#     name = "event"

#     def start_requests(self):
#         yield scrapy.Request(
#             url="https://example.org",
#             meta={
#                 "playwright": True,
#                 "playwright_page_event_handlers": {
#                     "dialog": handle_dialog,
#                     "response": "handle_response",
#                 },
#             },
#         )

#     async def handle_response(self, response: PlaywrightResponse) -> None:
#         logging.info(f"Received response with URL {response.url}")