from ..models import news_api_handler
from ..models import logging_handler

valid_categories = ("general", "world", "nation", "business", "technology", "entertainment", "sports", "science", "health")
def get_latest_news_by_category(category: str):
    if category in valid_categories:
        return news_api_handler.get_latest_news_by_category(category)
    else:
        logging_handler.write_error_log("Invalid category")