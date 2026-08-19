# wagtail-custom-base-page-template

A Wagtail project template configured to use a [custom base page model](https://docs.wagtail.org/en/latest/advanced_topics/customization/custom_base_page_models.html).

## Starting a new project

```bash
wagtail start mysite --template=https://github.com/wagtail/wagtail-custom-base-page-template/archive/main.zip
```

## Full starting instructions

For macOS / Linux:

```bash
python -m venv mysite/env
source mysite/env/bin/activate
pip install wagtail

wagtail start mysite --template=https://github.com/wagtail/wagtail-custom-base-page-template/archive/main.zip

cd mysite
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
