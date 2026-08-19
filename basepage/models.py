from django.db import models

from wagtail.models import AbstractPage


class BasePage(AbstractPage):
    # Define your custom fields here

    promote_panels = AbstractPage.promote_panels + [
        # Add your custom fields to promote_panels or content_panels as needed
    ]
