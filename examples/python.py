import os

from crawlora_livescore import LiveScoreClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with LiveScoreClient(api_key=api_key) as client:
    sports = client.sports()
    print('sports', sports)
    live_scores = client.live_scores(sport='football')
    print('live_scores', live_scores)
