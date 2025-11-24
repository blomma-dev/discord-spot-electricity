# Python bot for discord to fetch and show electricity prices

This bot was created for introduction to programming course at Lapland UAS. 
The bot calls the sahkonhintatanaan-api and fetches the prices for the current day.
It is possible to see the prices for the following day after around 3PM, but the logic is not implemented yet. The prices are for my own use, and include VAT and Fortum marginals.

## Installation
1. Clone or download this repo
2. Install the required modules with `pip install -r requirements.txt` (preferably in venv)
3. Create a discord bot api token at discord.com/developers
4. Replace the token with your own in the file `example-env.txt` and rename it to `.env` (do not publish your api key)
5. Run the bot

## Usage
- The bot has a main command (so far);
  - `hinta?`: shows the spot electricity prices
- You are free to modify this code as you see fit
- Check the POC image in the repo for more details