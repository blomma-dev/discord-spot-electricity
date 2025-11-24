# Import needed modules
import os
import discord
from datetime import datetime
from dotenv import load_dotenv
import requests

# define dates correctly for the discord bot
year = datetime.today().year
month = datetime.today().month
day = datetime.today().day

# define the url for the api call
url = f"https://www.sahkonhintatanaan.fi/api/v1/prices/{year}/{month:02d}-{day:02d}.json"

# load dotenv and define token for discord auth
load_dotenv()
TOKEN = os.getenv("SECRET_TOKEN")

# use requests module to do a GET request to the API
response = requests.get(url)

# Change the data from response to json format
data = response.json()

# init empty list for parsed data
parsed_data = []

# loop through the content in the data and add needed items to the parsed data list
for content in data:

    # the returned data from the API is in a funky format
    # so I needed to split the content and format it
    # then I calculated the c/kWh price and added Fortum margins + VAT
    # this is ugly, but I am not sure how to do this better..

    time_key = content['time_start'].split("T")[1].split(":00+")[0]
    calculated_price = "{:.2f}".format((content['EUR_per_kWh'] * 100) * 1.255 + 0.59)

    # after the data is cleaned and formatted, append it to list
    parsed_data.append((time_key, calculated_price))

# function for sending the data to discord
def send_data(parsed_data):

    # init final_data as empty string
    final_data = ""

    # loop through the content in parsed data
    # and format it for better readability
    for contents in range(len(parsed_data)):
        final_data += f"- {parsed_data[contents][0]} - {parsed_data[contents][1]} c/kWh\n"

    # after the data is formatted, cleaned and parsed
    # we can return it to the user
    return final_data

# specify discord specific configurations for the bot
# discords docs were not easy for me..
intents = discord.Intents.all()
client = discord.Client(intents=intents)

# when the bot is started and is ready
# -> print success
@client.event
async def on_ready():
    print(f"{client.user} connected successfully...\n")


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    # when the word "hinta?" is typed
    # the bot should respond with the final data
    if message.content.startswith('hinta?'):
        final_data = send_data(parsed_data)
        await message.channel.send(final_data)

    # added little easter eggs to ease
    # the frustration while coding this
    if message.content.startswith('toimiiks tää'):
        await message.channel.send('mitä kyselet??? korjaa koodis äläkä kysele')

    if message.content.startswith('tosimies'):
        await message.channel.send('testaa tuotannossa!')


# run the bot
client.run(TOKEN)  # pyright: ignore[reportArgumentType]


