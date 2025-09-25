import os
from datetime import datetime, timedelta, timezone

from dotenv import load_dotenv
import requests

load_dotenv()

bitrix_url = f'{os.getenv('BITRIX_WEBHOOK')}'


def get_leads():
    """Get the list of leads."""

    url = bitrix_url + 'crm.lead.list/'

    utc_plus_3 = timezone(timedelta(hours=3))
    two_hours_ago = datetime.now().astimezone(utc_plus_3) - timedelta(hours=10)

    params = {
        'select[]': [
            'ID',
            'NAME',
            'LAST_NAME',
            'EMAIL',
            'PHONE',
            'DATE_CREATE'
        ],
        'order[DATE_CREATE]': 'ASC',
        'filter[>=DATE_CREATE]': f'{two_hours_ago}',
        'filter[STATUS_ID]': 'NEW',
    }
    try:
        response = requests.get(url=url, params=params)
        response.raise_for_status()
    except requests.exceptions.HTTPError as e:
        print("An HTTP error occured:", e)
    except requests.exceptions.RequestException as e:
        print("A request error occured:", e)
    return response.json()


def add_comment(lead_id, comment):
    """Add comment to lead by id."""

    url = bitrix_url + 'crm.lead.update/'

    payload = {
        'id': lead_id,
        'fields': {
            'COMMENTS': f'{comment}',
        },
    }

    try:
        response = requests.post(url=url, json=payload)
        response.raise_for_status()
    except requests.exceptions.HTTPError as e:
        print("An HTTP error occured:", e)
    except requests.exceptions.RequestException as e:
        print("A request error occured:", e)
    return response.json()


def create_task(lead_id):
    """Create a new bitrix task."""

    url = bitrix_url + 'tasks.task.add/'

    utc_plus_3 = timezone(timedelta(hours=3))
    two_hours_plus = datetime.now().astimezone(utc_plus_3) + timedelta(hours=2)

    payload = {
        'fields': {
            'TITLE': f'Contact cleint: {lead_id}.',
            'DEADLINE': f'{two_hours_plus}',
            'CREATED_BY': 1,
            'RESPONSIBLE_ID': 1,
        },
    }

    try:
        response = requests.post(url=url, json=payload)
        response.raise_for_status()
    except requests.exceptions.HTTPError as e:
        print("An HTTP error occured:", e)
    except requests.exceptions.RequestException as e:
        print("A request error occured:", e)
    return response.json()
