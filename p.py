import os

from tweepy.streaming import StreamListener
from tweepy import OAuthHandler
from tweepy import Stream


# Twitter API credentials are read from the environment, never stored in code.
consumer_key = os.environ["TWITTER_CONSUMER_KEY"]
consumer_secret = os.environ["TWITTER_CONSUMER_SECRET"]
access_token = os.environ["TWITTER_ACCESS_TOKEN"]
access_token_secret = os.environ["TWITTER_ACCESS_TOKEN_SECRET"]


class StdOutListener(StreamListener):
    """Prints each received tweet (raw JSON) to stdout."""

    def on_data(self, data):
        print(data)
        return True

    def on_error(self, status):
        print("stream error:", status)
        # stop on rate limiting instead of reconnecting in a loop
        return status != 420


if __name__ == '__main__':
    listener = StdOutListener()
    auth = OAuthHandler(consumer_key, consumer_secret)
    auth.set_access_token(access_token, access_token_secret)
    stream = Stream(auth, listener)

    # keywords to follow
    stream.filter(track=['dollar'])
