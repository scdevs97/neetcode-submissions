class TimeMap(object):

    def __init__(self):
        self.map = defaultdict(list)

    def set(self, key, value, timestamp):
        """
        :type key: str
        :type value: str
        :type timestamp: int
        :rtype: None
        """
        self.map[key].append((timestamp, value))
        

    def get(self, key, timestamp):
        """
        :type key: str
        :type timestamp: int
        :rtype: str
        """
        possibleVals = self.map[key]
        if len(possibleVals) == 0:
            return "" 
            
        l = 0
        r = len(possibleVals) - 1
        
        while l < r:
            m = (l + r + 1)  // 2
            if possibleVals[m][0] == timestamp:
                return possibleVals[m][1]
            elif possibleVals[m][0] > timestamp:
                r = m - 1
            else:
                l = m
        if possibleVals[l][0] > timestamp:
            return ""
        return possibleVals[l][1]
        
        