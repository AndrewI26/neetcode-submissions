import heapq
class Twitter:

    def __init__(self):
        self.tweets: dict[int, list[tuple[int, int]]] = {} # userId -> (time, tweetId)[]
        self.time = 0
        self.follows: dict[int, set[int]] = {} # userId -> userId[]
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time -= 1
        if userId in self.tweets:
            self.tweets[userId].append((self.time, tweetId))
        else:
            self.tweets[userId] = [(self.time, tweetId)]
        

    def getNewsFeed(self, userId: int) -> List[int]:
        result = []
        for followee in self.follows.get(userId, set()) | {userId}:
            for time, tweet in self.tweets.get(followee, []):
                if len(result) < 10:
                    heapq.heappush(result, (time, tweet))
                else:
                    if result[0][0] > time:
                        heapq.heappushpop(result, (time, tweet))
        
        return [tweet for time, tweet in sorted(result)]
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        if followerId in self.follows:
            self.follows[followerId].add(followeeId)
        else:
            self.follows[followerId] = {followeeId}
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.follows:
            self.follows[followerId].discard(followeeId)
        
