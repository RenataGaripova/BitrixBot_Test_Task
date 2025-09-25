import os

from dotenv import load_dotenv
from telebot import TeleBot, types

from api_handlers import (
    create_task,
    add_comment,
    get_leads
)

load_dotenv()

bot = TeleBot(os.getenv('TELEGRAM_BOT_TOKEN'))


@bot.message_handler(commands=['start'])
def start_bot(message):
    """Process /start command."""
    chat_id = message.chat.id
    name = message.chat.first_name

    bot.send_message(
        chat_id=chat_id,
        text=f'Hello, {name}! '
        f'Use "/manage_leads" to see the list of new leads.'
    )


@bot.message_handler(commands=['manage_leads'])
def manage_leads(message):
    """Process /manage_leads command."""
    chat_id = message.chat.id

    response = get_leads()

    print(response)

    result = response.get('result')

    if result:
        for lead in result:
            id = lead.get('ID')
            name = lead.get('NAME')
            last_name = lead.get('LAST_NAME')
            phone = lead.get('PHONE')[0].get('VALUE')
            email = lead.get('PHONE')[0].get('EMAIL')

            message = (
                f'ID: {id}\n'
                f'Name: {name}\n'
                f'Last Name: {last_name}\n'
                f'Phone Number: {phone}\n'
                f'Email: {email}\n'
            )

            markup = types.InlineKeyboardMarkup()
            markup.add(types.InlineKeyboardButton(
                '✅ Called', callback_data=f'lead_called_{id}')
            )
            markup.add(types.InlineKeyboardButton(
                '💬 Wrote', callback_data=f'lead_wrote_{id}')
            )
            markup.add(types.InlineKeyboardButton(
                '⏳ Postpone for 2 hours', callback_data=f'lead_postpone_{id}')
            )

            bot.send_message(
                chat_id=chat_id,
                text=message,
                reply_markup=markup,
            )
    else:
        bot.send_message(
                chat_id=chat_id,
                text='No new leads yet.'
            )


@bot.callback_query_handler(func=lambda call: call.data.startswith('lead'))
def manager_call(call):
    chat_id = call.message.chat.id
    action = call.data[5:]

    if 'called' in action:
        lead_id = int(call.data.replace('lead_called_', ''))
        response = add_comment(lead_id=lead_id, comment='manager called')
    elif 'wrote' in action:
        lead_id = int(call.data.replace('lead_wrote_', ''))
        response = add_comment(lead_id=lead_id, comment='manager wrote')
    elif 'postpone' in action:
        lead_id = int(call.data.replace('lead_postpone_', ''))
        response = create_task(lead_id=lead_id)

    if response.get('result'):
        bot.send_message(
            chat_id=chat_id,
            text='The operation was performed successfully!',
        )
    else:
        bot.send_message(
            chat_id=chat_id,
            text='Something went wrong. Please, try again later.',
        )


def main():
    bot.polling()


if __name__ == '__main__':
    main()
