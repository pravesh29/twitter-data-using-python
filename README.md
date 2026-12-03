# Twitter streaming with Python

A small script that connects to the Twitter Streaming API with [Tweepy](https://www.tweepy.org/) and prints every tweet that matches a keyword. I wrote it in 2017 to collect tweets for text-analysis practice; the same stream later fed the conversation ideas for my hackathon chatbot.

## How it works

1. Authenticates with OAuth using credentials read from environment variables.
2. Opens a filtered stream (`track=['dollar']` by default).
3. Prints each incoming tweet as raw JSON, ready to be saved and cleaned.

## Run it

```bash
pip install "tweepy<4"
export TWITTER_CONSUMER_KEY=...
export TWITTER_CONSUMER_SECRET=...
export TWITTER_ACCESS_TOKEN=...
export TWITTER_ACCESS_TOKEN_SECRET=...
python p.py > tweets.jsonl
```

Change the keyword in `stream.filter(track=[...])` to follow another topic.

## Notes

- Written against Tweepy 3.x (`StreamListener` was removed in Tweepy 4).
- Twitter/X has since changed its API access tiers, so a new developer account may not have streaming access.
